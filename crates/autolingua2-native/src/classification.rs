//! Unicode edit distances, metric indexing and linear-space edit alignment.
use std::collections::BTreeMap;
use std::panic::{catch_unwind, AssertUnwindSafe};
use std::sync::atomic::{AtomicBool, Ordering};
use std::sync::{mpsc, Arc};
use std::time::Duration;

use pyo3::prelude::*;
use rayon::prelude::*;

type EditSpan = (String, usize, usize, usize, usize);
type CancelCheck<'a> = dyn Fn() -> PyResult<()> + Sync + 'a;

// Avoid dispatching tiny comparisons to the pool.
const PARALLEL_WORK: usize = 32_768;
const HIST_BINS: usize = 64;
const GROUP_PARALLEL_CANDIDATES: usize = 128;
const MAX_BANDED_ALIGN_CELLS: usize = 4_000_000;

fn check_cancelled(cancel: &Py<PyAny>) -> PyResult<()> {
    Python::attach(|py| cancel.call0(py).map(|_| ()))
}

fn shared_cancel(flag: &AtomicBool) -> PyResult<()> {
    if flag.load(Ordering::Relaxed) {
        Err(pyo3::exceptions::PyRuntimeError::new_err("Classification cancelled"))
    } else {
        Ok(())
    }
}

fn run_parallel<R, F>(cancel: Py<PyAny>, operation: F) -> PyResult<R>
where
    R: Send + 'static,
    F: FnOnce(Arc<AtomicBool>) -> PyResult<R> + Send + 'static,
{
    check_cancelled(&cancel)?;
    let cancelled = Arc::new(AtomicBool::new(false));
    let worker_cancelled = Arc::clone(&cancelled);
    let (sender, receiver) = mpsc::sync_channel(1);
    rayon::spawn(move || {
        let result = catch_unwind(AssertUnwindSafe(|| operation(worker_cancelled)))
            .unwrap_or_else(|_| Err(pyo3::exceptions::PyRuntimeError::new_err("Classification worker panicked")));
        let _ = sender.send(result);
    });
    let mut cancellation_error = None;
    loop {
        // Python ContextVars belong to the calling thread. Never call this on pool workers.
        if cancellation_error.is_none() {
            if let Err(error) = check_cancelled(&cancel) {
                cancelled.store(true, Ordering::Relaxed);
                cancellation_error = Some(error);
            }
        }
        match receiver.recv_timeout(Duration::from_millis(25)) {
            Ok(result) => {
                if let Some(error) = cancellation_error {
                    return Err(error);
                }
                check_cancelled(&cancel)?;
                return result;
            }
            Err(mpsc::RecvTimeoutError::Timeout) => {}
            Err(mpsc::RecvTimeoutError::Disconnected) => {
                return Err(cancellation_error.unwrap_or_else(|| {
                    pyo3::exceptions::PyRuntimeError::new_err("Classification worker disconnected")
                }));
            }
        }
    }
}

fn trim_equal<'a>(a: &'a [char], b: &'a [char]) -> (&'a [char], &'a [char], usize) {
    let prefix = a.iter().zip(b).take_while(|(x, y)| x == y).count();
    let a = &a[prefix..];
    let b = &b[prefix..];
    let suffix = a.iter().rev().zip(b.iter().rev()).take_while(|(x, y)| x == y).count();
    (&a[..a.len() - suffix], &b[..b.len() - suffix], prefix)
}

fn edit_distance(
    a: &[char], b: &[char], limit: Option<usize>, cancel: &CancelCheck<'_>,
) -> PyResult<Option<usize>> {
    cancel()?;
    let (a, b, _) = trim_equal(a, b);
    let (a, b) = if a.len() >= b.len() { (a, b) } else { (b, a) };
    let bound = limit.unwrap_or(a.len()).min(a.len());
    if a.len() - b.len() > bound {
        return Ok(None);
    }
    if b.is_empty() {
        return Ok(Some(a.len()));
    }
    let infinity = bound.saturating_add(1);
    let mut previous = vec![infinity; b.len() + 1];
    for (j, value) in previous.iter_mut().enumerate().take(bound.saturating_add(1)) {
        *value = j;
    }
    let mut current = vec![infinity; b.len() + 1];
    for i in 1..=a.len() {
        if i % 256 == 0 {
            cancel()?;
        }
        let start = i.saturating_sub(bound).max(1);
        let end = i.saturating_add(bound).min(b.len());
        current[0] = if i <= bound { i } else { infinity };
        if start > 1 {
            current[start - 1] = infinity;
        }
        let mut minimum = current[0];
        for j in start..=end {
            current[j] = (previous[j] + 1)
                .min(current[j - 1] + 1)
                .min(previous[j - 1] + usize::from(a[i - 1] != b[j - 1]))
                .min(infinity);
            minimum = minimum.min(current[j]);
        }
        if end < b.len() {
            current[end + 1] = infinity;
        }
        if minimum > bound {
            return Ok(None);
        }
        std::mem::swap(&mut previous, &mut current);
    }
    Ok((previous[b.len()] <= bound).then_some(previous[b.len()]))
}

fn exact_distance(a: &[char], b: &[char], cancel: &CancelCheck<'_>) -> PyResult<usize> {
    cancel()?;
    let (ta, tb, _) = trim_equal(a, b);
    let (short, long) = if ta.len() <= tb.len() { (ta, tb) } else { (tb, ta) };
    if short.is_empty() {
        return Ok(long.len());
    }
    if short.len() <= 64 {
        let s_u32: Vec<u32> = short.iter().map(|&c| c as u32).collect();
        let l_u32: Vec<u32> = long.iter().map(|&c| c as u32).collect();
        return Ok(myers_distance(&s_u32, &l_u32, None).unwrap_or(long.len()));
    }
    let max_len = long.len();
    let mut bound = (long.len() - short.len()).max(32).min(max_len);
    loop {
        if let Some(d) = edit_distance(short, long, Some(bound), cancel)? {
            return Ok(d);
        }
        if bound >= max_len {
            return Err(pyo3::exceptions::PyRuntimeError::new_err(
                "Unbounded edit distance was rejected",
            ));
        }
        bound = bound.saturating_mul(2).min(max_len);
    }
}

#[pyfunction]
pub fn distances(
    py: Python<'_>, a: &str, jobs: Vec<(String, Option<usize>)>, cancel: Py<PyAny>,
) -> PyResult<Vec<Option<usize>>> {
    let a: Vec<char> = a.chars().collect();
    let jobs: Vec<(Vec<char>, Option<usize>)> = jobs.into_iter()
        .map(|(value, limit)| (value.chars().collect(), limit)).collect();
    let work = jobs.iter().fold(0usize, |total, (b, _)| total.saturating_add(a.len().saturating_mul(b.len())));
    py.detach(move || {
        if jobs.len() >= 2 && work >= PARALLEL_WORK {
            run_parallel(cancel, move |flag| {
                let check = || shared_cancel(&flag);
                jobs.into_par_iter().map(|(b, limit)| edit_distance(&a, &b, limit, &check)).collect()
            })
        } else {
            let check = || check_cancelled(&cancel);
            jobs.into_iter().map(|(b, limit)| edit_distance(&a, &b, limit, &check)).collect()
        }
    })
}

#[derive(Clone)]
struct Node {
    value: Vec<char>,
    key: usize,
    children: BTreeMap<usize, usize>,
}

/// A BK-tree over the actual edit-distance metric, not normalized similarity.
#[pyclass]
pub struct DistanceIndex {
    nodes: Arc<Vec<Node>>,
}

fn query_nodes(
    nodes: &[Node], value: &[char], radius: usize, cancel: &CancelCheck<'_>, parallel: bool,
) -> PyResult<Vec<(usize, usize)>> {
    cancel()?;
    let mut result = Vec::new();
    let mut frontier = if nodes.is_empty() { Vec::new() } else { vec![0] };
    while !frontier.is_empty() {
        let work = frontier.iter().fold(0usize, |total, &position| {
            total.saturating_add(value.len().saturating_mul(nodes[position].value.len()))
        });
        let evaluate = |&position: &usize| {
            exact_distance(value, &nodes[position].value, cancel).map(|d| (position, d))
        };
        let evaluated: Vec<(usize, usize)> = if parallel && frontier.len() >= 2 && work >= PARALLEL_WORK {
            frontier.par_iter().map(evaluate).collect::<PyResult<_>>()?
        } else {
            frontier.iter().map(evaluate).collect::<PyResult<_>>()?
        };
        frontier.clear();
        for (position, d) in evaluated {
            let node = &nodes[position];
            if d <= radius {
                result.push((node.key, d));
            }
            for (_, &child) in node.children.range(d.saturating_sub(radius)..=d.saturating_add(radius)) {
                frontier.push(child);
            }
        }
    }
    Ok(result)
}

#[pymethods]
impl DistanceIndex {
    #[new]
    fn new() -> Self {
        Self { nodes: Arc::new(Vec::new()) }
    }

    fn add(&mut self, py: Python<'_>, value: &str, key: usize, cancel: Py<PyAny>) -> PyResult<()> {
        let value: Vec<char> = value.chars().collect();
        let nodes = Arc::make_mut(&mut self.nodes);
        py.detach(|| {
            check_cancelled(&cancel)?;
            let check = || check_cancelled(&cancel);
            if nodes.is_empty() {
                nodes.push(Node { value, key, children: BTreeMap::new() });
                return Ok(());
            }
            let mut position = 0;
            loop {
                let d = exact_distance(&value, &nodes[position].value, &check)?;
                if let Some(&next) = nodes[position].children.get(&d) {
                    position = next;
                } else {
                    let next = nodes.len();
                    nodes[position].children.insert(d, next);
                    nodes.push(Node { value, key, children: BTreeMap::new() });
                    return Ok(());
                }
            }
        })
    }

    fn query(
        &self, py: Python<'_>, value: &str, radius: usize, cancel: Py<PyAny>,
    ) -> PyResult<Vec<(usize, usize)>> {
        let value: Vec<char> = value.chars().collect();
        let nodes = Arc::clone(&self.nodes);
        py.detach(move || {
            if nodes.len() >= 8 {
                run_parallel(cancel, move |flag| {
                    let check = || shared_cancel(&flag);
                    query_nodes(&nodes, &value, radius, &check, true)
                })
            } else {
                let check = || check_cancelled(&cancel);
                query_nodes(&nodes, &value, radius, &check, false)
            }
        })
    }
}

fn cost_row(a: &[char], b: &[char], cancel: &CancelCheck<'_>) -> PyResult<Vec<usize>> {
    let mut previous: Vec<usize> = (0..=b.len()).collect();
    let mut current = vec![0; b.len() + 1];
    for (i, ac) in a.iter().enumerate() {
        if i % 256 == 0 {
            cancel()?;
        }
        current[0] = i + 1;
        for (j, bc) in b.iter().enumerate() {
            current[j + 1] = (current[j] + 1)
                .min(previous[j + 1] + 1)
                .min(previous[j] + usize::from(ac != bc));
        }
        std::mem::swap(&mut previous, &mut current);
    }
    Ok(previous)
}

fn align_small(
    a: &[char], b: &[char], x: usize, y: usize, output: &mut Vec<EditSpan>, cancel: &CancelCheck<'_>,
) -> PyResult<()> {
    let width = b.len() + 1;
    let mut costs = vec![0; (a.len() + 1) * width];
    for i in 0..=a.len() {
        costs[i * width] = i;
    }
    for j in 0..width {
        costs[j] = j;
    }
    for i in 1..=a.len() {
        if i % 256 == 0 {
            cancel()?;
        }
        for j in 1..=b.len() {
            costs[i * width + j] = (costs[(i - 1) * width + j] + 1)
                .min(costs[i * width + j - 1] + 1)
                .min(costs[(i - 1) * width + j - 1] + usize::from(a[i - 1] != b[j - 1]));
        }
    }
    let (mut i, mut j) = (a.len(), b.len());
    let mut reversed = Vec::new();
    while i > 0 || j > 0 {
        if i > 0 && j > 0 && costs[i * width + j]
            == costs[(i - 1) * width + j - 1] + usize::from(a[i - 1] != b[j - 1])
        {
            if a[i - 1] != b[j - 1] {
                reversed.push(("replace".to_owned(), x + i - 1, x + i, y + j - 1, y + j));
            }
            i -= 1;
            j -= 1;
        } else if i > 0 && costs[i * width + j] == costs[(i - 1) * width + j] + 1 {
            reversed.push(("delete".to_owned(), x + i - 1, x + i, y + j, y + j));
            i -= 1;
        } else {
            reversed.push(("insert".to_owned(), x + i, x + i, y + j - 1, y + j));
            j -= 1;
        }
    }
    output.extend(reversed.into_iter().rev());
    Ok(())
}

fn align(
    a: &[char], b: &[char], x: usize, y: usize, output: &mut Vec<EditSpan>, cancel: &CancelCheck<'_>,
) -> PyResult<()> {
    cancel()?;
    let (a, b, prefix) = trim_equal(a, b);
    let (x, y) = (x + prefix, y + prefix);
    if a.is_empty() {
        if !b.is_empty() {
            output.push(("insert".to_owned(), x, x, y, y + b.len()));
        }
    } else if b.is_empty() {
        output.push(("delete".to_owned(), x, x + a.len(), y, y));
    } else if a.len() == 1 || b.len() == 1 {
        align_small(a, b, x, y, output, cancel)?;
    } else {
        let middle = a.len() / 2;
        let split = {
            let left = cost_row(&a[..middle], b, cancel)?;
            let reversed_a: Vec<char> = a[middle..].iter().rev().copied().collect();
            let reversed_b: Vec<char> = b.iter().rev().copied().collect();
            let right = cost_row(&reversed_a, &reversed_b, cancel)?;
            let mut best_split = 0;
            let mut best_cost = usize::MAX;
            for j in 0..=b.len() {
                let cost = left[j] + right[b.len() - j];
                if cost < best_cost {
                    best_split = j;
                    best_cost = cost;
                }
            }
            best_split
        };
        align(&a[..middle], &b[..split], x, y, output, cancel)?;
        align(&a[middle..], &b[split..], x + middle, y + split, output, cancel)?;
    }
    Ok(())
}

fn align_banded(
    a: &[char], b: &[char], x: usize, y: usize, bound: usize,
    output: &mut Vec<EditSpan>, cancel: &CancelCheck<'_>,
) -> PyResult<bool> {
    let m = a.len();
    let n = b.len();
    if m.abs_diff(n) > bound {
        return Ok(false);
    }
    let Some(band_width) = bound.checked_mul(2).and_then(|v| v.checked_add(1)) else {
        return Ok(false);
    };
    let Some(cells) = (m + 1).checked_mul(band_width) else {
        return Ok(false);
    };
    if cells > MAX_BANDED_ALIGN_CELLS {
        return Ok(false);
    }

    const INF: u32 = u32::MAX / 2;
    let bound_u32 = u32::try_from(bound).unwrap_or(INF);
    let mut costs = vec![INF; cells];
    for j in 0..=bound.min(n) {
        costs[j + bound] = j as u32;
    }
    for i in 1..=m {
        if i % 256 == 0 {
            cancel()?;
        }
        let j_start = i.saturating_sub(bound);
        let j_end = i.saturating_add(bound).min(n);
        let row_off = i * band_width;
        let prev_off = (i - 1) * band_width;
        for j in j_start..=j_end {
            let col = j + bound - i;
            if j == 0 {
                costs[row_off + col] = i as u32;
                continue;
            }
            let sub_cost = costs[prev_off + col] + u32::from(a[i - 1] != b[j - 1]);
            let del_cost = if col + 1 < band_width {
                costs[prev_off + col + 1] + 1
            } else {
                INF
            };
            let ins_cost = if col > 0 {
                costs[row_off + col - 1] + 1
            } else {
                INF
            };
            costs[row_off + col] = sub_cost.min(del_cost).min(ins_cost).min(INF);
        }
    }

    let final_col = n + bound - m;
    if costs[m * band_width + final_col] > bound_u32 {
        return Ok(false);
    }

    let (mut i, mut j) = (m, n);
    let mut reversed = Vec::new();
    while i > 0 || j > 0 {
        let col = j + bound - i;
        let cur = costs[i * band_width + col];
        if i > 0 && j > 0 && cur == costs[(i - 1) * band_width + col] + u32::from(a[i - 1] != b[j - 1]) {
            if a[i - 1] != b[j - 1] {
                reversed.push(("replace".to_owned(), x + i - 1, x + i, y + j - 1, y + j));
            }
            i -= 1;
            j -= 1;
        } else if i > 0 && col + 1 < band_width && cur == costs[(i - 1) * band_width + col + 1] + 1 {
            reversed.push(("delete".to_owned(), x + i - 1, x + i, y + j, y + j));
            i -= 1;
        } else {
            reversed.push(("insert".to_owned(), x + i, x + i, y + j - 1, y + j));
            j -= 1;
        }
    }
    output.extend(reversed.into_iter().rev());
    Ok(true)
}

fn edit_spans(a: &[char], b: &[char], cancel: &CancelCheck<'_>) -> PyResult<Vec<EditSpan>> {
    let mut edits = Vec::new();
    let (ta, tb, prefix) = trim_equal(a, b);
    if ta.is_empty() {
        if !tb.is_empty() {
            edits.push(("insert".to_owned(), prefix, prefix, prefix, prefix + tb.len()));
        }
    } else if tb.is_empty() {
        edits.push(("delete".to_owned(), prefix, prefix + ta.len(), prefix, prefix));
    } else {
        let d = exact_distance(ta, tb, cancel)?;
        if !align_banded(ta, tb, prefix, prefix, d, &mut edits, cancel)? {
            align(ta, tb, prefix, prefix, &mut edits, cancel)?;
        }
    }
    let mut merged: Vec<EditSpan> = Vec::new();
    for edit in edits {
        if let Some(last) = merged.last_mut() {
            if last.0 == edit.0 && last.2 == edit.1 && last.4 == edit.3 {
                last.2 = edit.2;
                last.4 = edit.4;
                continue;
            }
        }
        merged.push(edit);
    }
    Ok(merged)
}

fn analyze(
    a: &[char], a_comparison: &[char], b: &[char], b_comparison: &[char], cancel: &CancelCheck<'_>,
) -> PyResult<(usize, Vec<EditSpan>)> {
    let edits = exact_distance(a_comparison, b_comparison, cancel)?;
    let spans = edit_spans(a, b, cancel)?;
    Ok((edits, spans))
}

#[pyfunction]
pub fn analyze_batch(
    py: Python<'_>, a: &str, a_comparison: &str, jobs: Vec<(String, String)>, cancel: Py<PyAny>,
) -> PyResult<Vec<(usize, Vec<EditSpan>)>> {
    let a: Vec<char> = a.chars().collect();
    let a_comparison: Vec<char> = a_comparison.chars().collect();
    let jobs: Vec<(Vec<char>, Vec<char>)> = jobs.into_iter()
        .map(|(b, comparison)| (b.chars().collect(), comparison.chars().collect())).collect();
    let work = jobs.iter().fold(0usize, |total, (b, comparison)| {
        total.saturating_add(a.len().saturating_mul(b.len()))
            .saturating_add(a_comparison.len().saturating_mul(comparison.len()))
    });
    py.detach(move || {
        if jobs.len() >= 2 && work >= PARALLEL_WORK {
            run_parallel(cancel, move |flag| {
                let check = || shared_cancel(&flag);
                jobs.into_par_iter().map(|(b, comparison)| analyze(&a, &a_comparison, &b, &comparison, &check)).collect()
            })
        } else {
            let check = || check_cancelled(&cancel);
            jobs.into_iter().map(|(b, comparison)| analyze(&a, &a_comparison, &b, &comparison, &check)).collect()
        }
    })
}

#[pyfunction]
pub fn analyze_pairs(
    py: Python<'_>,
    jobs: Vec<(String, String, String, String)>,
    cancel: Py<PyAny>,
) -> PyResult<Vec<(usize, Vec<EditSpan>)>> {
    let jobs: Vec<(Vec<char>, Vec<char>, Vec<char>, Vec<char>)> = jobs
        .into_iter()
        .map(|(a, a_comp, b, b_comp)| (
            a.chars().collect(),
            a_comp.chars().collect(),
            b.chars().collect(),
            b_comp.chars().collect(),
        ))
        .collect();
    let work = jobs.iter().fold(0usize, |total, (a, a_comp, b, b_comp)| {
        total
            .saturating_add(a.len().saturating_mul(b.len()))
            .saturating_add(a_comp.len().saturating_mul(b_comp.len()))
    });
    py.detach(move || {
        if jobs.len() >= 2 && (jobs.len() >= 8 || work >= PARALLEL_WORK) {
            run_parallel(cancel, move |flag| {
                let check = || shared_cancel(&flag);
                jobs.into_par_iter()
                    .map(|(a, a_comp, b, b_comp)| analyze(&a, &a_comp, &b, &b_comp, &check))
                    .collect()
            })
        } else {
            let check = || check_cancelled(&cancel);
            jobs.into_iter()
                .map(|(a, a_comp, b, b_comp)| analyze(&a, &a_comp, &b, &b_comp, &check))
                .collect()
        }
    })
}

pub fn register(module: &Bound<'_, PyModule>) -> PyResult<()> {
    module.add_class::<DistanceIndex>()?;
    module.add_function(wrap_pyfunction!(distances, module)?)?;
    module.add_function(wrap_pyfunction!(analyze_batch, module)?)?;
    module.add_function(wrap_pyfunction!(analyze_pairs, module)?)?;
    module.add_function(wrap_pyfunction!(group_similar, module)?)?;
    Ok(())
}

#[derive(Clone)]
struct PreparedText {
    chars: Vec<u32>,
    hist: [u32; HIST_BINS],
}

impl PreparedText {
    fn from_str(text: &str) -> Self {
        let mut chars = Vec::with_capacity(text.len());
        let mut hist = [0u32; HIST_BINS];
        for ch in text.chars() {
            let code = ch as u32;
            chars.push(code);
            hist[hist_bin(code)] += 1;
        }
        Self { chars, hist }
    }
}

#[inline]
fn hist_bin(code: u32) -> usize {
    ((code.wrapping_mul(0x9e37_79b1)) >> 26) as usize
}

#[inline]
fn hist_lower_bound(a: &[u32; HIST_BINS], b: &[u32; HIST_BINS]) -> usize {
    let mut pos = 0usize;
    let mut neg = 0usize;
    for k in 0..HIST_BINS {
        let av = a[k];
        let bv = b[k];
        if av > bv {
            pos += (av - bv) as usize;
        } else {
            neg += (bv - av) as usize;
        }
    }
    pos.max(neg)
}

#[inline]
fn trim_equal_u32<'a>(a: &'a [u32], b: &'a [u32]) -> (&'a [u32], &'a [u32]) {
    let prefix = a.iter().zip(b).take_while(|(x, y)| x == y).count();
    let a = &a[prefix..];
    let b = &b[prefix..];
    let suffix = a.iter().rev().zip(b.iter().rev()).take_while(|(x, y)| x == y).count();
    (&a[..a.len() - suffix], &b[..b.len() - suffix])
}

/// Myers bit-parallel Levenshtein distance for 1 <= a.len() <= 64 and a.len() <= b.len().
fn myers_distance(a: &[u32], b: &[u32], bound: Option<usize>) -> Option<usize> {
    let m = a.len();
    debug_assert!((1..=64).contains(&m));
    debug_assert!(m <= b.len());

    let mut ascii_masks = [0u64; 128];
    let mut non_ascii = [(0u32, 0u64); 64];
    let mut non_ascii_len = 0usize;

    for (i, &code) in a.iter().enumerate() {
        let bit = 1u64 << i;
        if code < 128 {
            ascii_masks[code as usize] |= bit;
        } else {
            let mut found = false;
            for entry in &mut non_ascii[..non_ascii_len] {
                if entry.0 == code {
                    entry.1 |= bit;
                    found = true;
                    break;
                }
            }
            if !found {
                non_ascii[non_ascii_len] = (code, bit);
                non_ascii_len += 1;
            }
        }
    }

    let mut pv: u64 = u64::MAX;
    let mut mv: u64 = 0;
    let mut score = m;
    let high_bit: u64 = 1u64 << (m - 1);
    let b_len = b.len();

    for (j, &bc) in b.iter().enumerate() {
        let eq = if bc < 128 {
            ascii_masks[bc as usize]
        } else {
            let mut mask = 0u64;
            for &(code, bit) in &non_ascii[..non_ascii_len] {
                if code == bc {
                    mask = bit;
                    break;
                }
            }
            mask
        };

        let xv = eq | mv;
        let xh = (((eq & pv).wrapping_add(pv)) ^ pv) | eq;
        let mut ph = mv | !(xh | pv);
        let mut mh = pv & xh;
        if (ph & high_bit) != 0 {
            score += 1;
        } else if (mh & high_bit) != 0 {
            score -= 1;
        }
        ph = (ph << 1) | 1;
        mh <<= 1;
        pv = mh | !(xv | ph);
        mv = ph & xv;

        if let Some(limit) = bound {
            let remaining = b_len - 1 - j;
            if score > limit.saturating_add(remaining) {
                return None;
            }
        }
    }

    match bound {
        Some(limit) if score > limit => None,
        _ => Some(score),
    }
}

fn fast_edit_distance(
    a: &PreparedText,
    b: &PreparedText,
    limit: Option<usize>,
    prev_buf: &mut Vec<usize>,
    curr_buf: &mut Vec<usize>,
) -> Option<usize> {
    let la = a.chars.len();
    let lb = b.chars.len();
    let max_len = la.max(lb);
    let len_diff = la.abs_diff(lb);
    if let Some(limit_val) = limit {
        let bound = limit_val.min(max_len);
        if len_diff > bound || hist_lower_bound(&a.hist, &b.hist) > bound {
            return None;
        }
    }

    let (ta, tb) = trim_equal_u32(&a.chars, &b.chars);
    let (short, long) = if ta.len() <= tb.len() { (ta, tb) } else { (tb, ta) };
    let bound = limit.unwrap_or(long.len()).min(long.len());
    if long.len() - short.len() > bound {
        return None;
    }
    if short.is_empty() {
        return Some(long.len());
    }
    if short.len() <= 64 {
        return myers_distance(short, long, limit);
    }

    // Fallback for strings whose trimmed shorter part exceeds 64 chars: Ukkonen banded DP with reused buffers.
    let infinity = bound.saturating_add(1);
    let width = short.len() + 1;
    prev_buf.clear();
    prev_buf.resize(width, infinity);
    for (j, value) in prev_buf.iter_mut().enumerate().take(bound.saturating_add(1)) {
        *value = j;
    }
    curr_buf.clear();
    curr_buf.resize(width, infinity);

    for i in 1..=long.len() {
        let start = i.saturating_sub(bound).max(1);
        let end = i.saturating_add(bound).min(short.len());
        curr_buf[0] = if i <= bound { i } else { infinity };
        if start > 1 {
            curr_buf[start - 1] = infinity;
        }
        let mut minimum = curr_buf[0];
        let lc = long[i - 1];
        for j in start..=end {
            let cost = (prev_buf[j] + 1)
                .min(curr_buf[j - 1] + 1)
                .min(prev_buf[j - 1] + usize::from(lc != short[j - 1]))
                .min(infinity);
            curr_buf[j] = cost;
            minimum = minimum.min(cost);
        }
        if end < short.len() {
            curr_buf[end + 1] = infinity;
        }
        if minimum > bound {
            return None;
        }
        std::mem::swap(prev_buf, curr_buf);
    }
    let result = prev_buf[short.len()];
    (result <= bound).then_some(result)
}

#[inline]
fn allowed_edits(a_len: usize, b_len: usize, numerator: usize, denominator: usize) -> usize {
    (denominator - numerator) * a_len.max(b_len) / denominator
}

/// Compare two fractions (num_a / den_a) > (num_b / den_b) where denominators are >= 1.
#[inline]
fn score_gt(num_a: i128, den_a: i128, num_b: i128, den_b: i128) -> bool {
    num_a * den_b > num_b * den_a
}

#[inline]
fn score_le(num_a: i128, den_a: i128, num_b: i128, den_b: i128) -> bool {
    num_a * den_b <= num_b * den_a
}

struct SimilarCluster {
    members: Vec<usize>,
    radius: usize,
    min_length: usize,
}

#[pyfunction]
pub fn group_similar(
    py: Python<'_>,
    texts: Vec<String>,
    indices: Vec<usize>,
    numerator: usize,
    denominator: usize,
    cancel: Py<PyAny>,
    progress: Py<PyAny>,
) -> PyResult<Vec<Vec<usize>>> {
    if numerator == 0 || denominator == 0 || numerator > denominator {
        return Err(pyo3::exceptions::PyValueError::new_err(
            "Invalid similarity threshold fraction",
        ));
    }

    let total = indices.len();
    let prepared: Arc<Vec<PreparedText>> = Arc::new(
        py.detach(|| texts.par_iter().map(|s| PreparedText::from_str(s)).collect()),
    );

    let mut clusters: Vec<SimilarCluster> = Vec::new();
    let mut length_buckets: BTreeMap<usize, Vec<usize>> = BTreeMap::new();
    let mut prev_buf = Vec::new();
    let mut curr_buf = Vec::new();
    let mut known_marks: Vec<u32> = Vec::new();
    let mut known_values: Vec<usize> = Vec::new();
    let mut mark_epoch: u32 = 0;

    py.detach(|| -> PyResult<Vec<Vec<usize>>> {
        for (position, &unit_index) in indices.iter().enumerate() {
            check_cancelled(&cancel)?;
            let value = &prepared[unit_index];
            let v_len = value.chars.len();
            if v_len == 0 {
                continue;
            }
            if position % 128 == 0 {
                Python::attach(|py| progress.call1(py, (position, total)))?;
            }

            // Representatives outside [min_rep_len, max_rep_len] cannot be within allowed_edits(v_len, rep_len).
            let min_rep_len = (v_len * numerator) / denominator;
            let max_rep_len = (v_len * denominator) / numerator;

            let mut candidate_reps: Vec<(usize, usize)> = Vec::new();
            for (_, bucket) in length_buckets.range(min_rep_len..=max_rep_len) {
                for &cluster_index in bucket {
                    candidate_reps.push((cluster_index, clusters[cluster_index].members[0]));
                }
            }

            let mut matching_reps: Vec<(usize, usize)> = if candidate_reps.len() >= GROUP_PARALLEL_CANDIDATES {
                let prepared_ref = Arc::clone(&prepared);
                let cancel_ref = Python::attach(|py| cancel.clone_ref(py));
                run_parallel(cancel_ref, move |flag| {
                    let mut hits: Vec<(usize, usize)> = candidate_reps
                        .into_par_iter()
                        .map_init(
                            || (Vec::new(), Vec::new()),
                            |(p_buf, c_buf), (cluster_index, rep_index)| -> PyResult<Option<(usize, usize)>> {
                                shared_cancel(&flag)?;
                                let v = &prepared_ref[unit_index];
                                let r = &prepared_ref[rep_index];
                                let limit = allowed_edits(v.chars.len(), r.chars.len(), numerator, denominator);
                                Ok(fast_edit_distance(v, r, Some(limit), p_buf, c_buf).map(|d| (cluster_index, d)))
                            },
                        )
                        .collect::<PyResult<Vec<_>>>()?
                        .into_iter()
                        .flatten()
                        .collect();
                    hits.sort_unstable_by_key(|&(cluster_index, _)| cluster_index);
                    Ok(hits)
                })?
            } else {
                let mut hits = Vec::new();
                for (cluster_index, rep_index) in candidate_reps {
                    let rep = &prepared[rep_index];
                    let limit = allowed_edits(v_len, rep.chars.len(), numerator, denominator);
                    if let Some(d) = fast_edit_distance(value, rep, Some(limit), &mut prev_buf, &mut curr_buf) {
                        hits.push((cluster_index, d));
                    }
                }
                hits.sort_unstable_by_key(|&(cluster_index, _)| cluster_index);
                hits
            };

            let mut candidates: Vec<(usize, usize, Vec<(usize, usize)>)> = Vec::new();
            for (cluster_index, rep_distance) in matching_reps.drain(..) {
                check_cancelled(&cancel)?;
                let cluster = &clusters[cluster_index];
                let rep_index = cluster.members[0];
                let mut known = Vec::new();
                known.push((rep_index, rep_distance));

                let mut guaranteed =
                    rep_distance + cluster.radius <= allowed_edits(v_len, cluster.min_length, numerator, denominator);
                if !guaranteed {
                    guaranteed = true;
                    for &member in &cluster.members[1..] {
                        check_cancelled(&cancel)?;
                        let m = &prepared[member];
                        let limit = allowed_edits(v_len, m.chars.len(), numerator, denominator);
                        match fast_edit_distance(value, m, Some(limit), &mut prev_buf, &mut curr_buf) {
                            Some(d) => known.push((member, d)),
                            None => {
                                guaranteed = false;
                                break;
                            }
                        }
                    }
                }
                if guaranteed {
                    candidates.push((cluster_index, rep_distance, known));
                }
            }

            let mut chosen: Option<(usize, usize)> = None;
            if candidates.len() == 1 {
                chosen = Some((candidates[0].0, candidates[0].1));
            } else if candidates.len() > 1 {
                if known_marks.len() < prepared.len() {
                    known_marks.resize(prepared.len(), 0);
                    known_values.resize(prepared.len(), 0);
                }
                let mut best_num: i128 = -1;
                let mut best_den: i128 = 1;
                for (cluster_index, rep_distance, known) in candidates {
                    mark_epoch = mark_epoch.wrapping_add(1);
                    if mark_epoch == 0 {
                        known_marks.fill(0);
                        mark_epoch = 1;
                    }
                    for (member, edits) in known {
                        known_marks[member] = mark_epoch;
                        known_values[member] = edits;
                    }
                    let mut score_num: i128 = 1;
                    let mut score_den: i128 = 1;
                    for &member in &clusters[cluster_index].members {
                        check_cancelled(&cancel)?;
                        let edits = if known_marks[member] == mark_epoch {
                            known_values[member]
                        } else {
                            fast_edit_distance(value, &prepared[member], None, &mut prev_buf, &mut curr_buf)
                                .ok_or_else(|| {
                                    pyo3::exceptions::PyRuntimeError::new_err(
                                        "Unbounded edit distance was rejected",
                                    )
                                })?
                        };
                        let m_len = prepared[member].chars.len();
                        let pair_len = v_len.max(m_len);
                        let (sim_num, sim_den) = if pair_len == 0 {
                            (1i128, 1i128)
                        } else {
                            ((pair_len - edits) as i128, pair_len as i128)
                        };
                        if score_gt(score_num, score_den, sim_num, sim_den) {
                            score_num = sim_num;
                            score_den = sim_den;
                        }
                        if score_le(score_num, score_den, best_num, best_den) {
                            break;
                        }
                    }
                    if score_gt(score_num, score_den, best_num, best_den) {
                        chosen = Some((cluster_index, rep_distance));
                        best_num = score_num;
                        best_den = score_den;
                    }
                }
            }

            match chosen {
                None => {
                    let cluster_index = clusters.len();
                    length_buckets.entry(v_len).or_default().push(cluster_index);
                    clusters.push(SimilarCluster {
                        members: vec![unit_index],
                        radius: 0,
                        min_length: v_len,
                    });
                }
                Some((cluster_index, rep_distance)) => {
                    let cluster = &mut clusters[cluster_index];
                    cluster.members.push(unit_index);
                    cluster.radius = cluster.radius.max(rep_distance);
                    cluster.min_length = cluster.min_length.min(v_len);
                }
            }
        }

        Ok(clusters
            .into_iter()
            .filter(|c| c.members.len() >= 2)
            .map(|c| c.members)
            .collect())
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    fn ok_check() -> PyResult<()> {
        Ok(())
    }

    fn apply_spans(a: &[char], b: &[char], spans: &[EditSpan]) -> Vec<char> {
        let mut out = Vec::new();
        let mut pos = 0usize;
        for (kind, s_start, s_end, t_start, t_end) in spans {
            out.extend_from_slice(&a[pos..*s_start]);
            match kind.as_str() {
                "replace" | "insert" => out.extend_from_slice(&b[*t_start..*t_end]),
                "delete" => {}
                other => panic!("unexpected span kind: {other}"),
            }
            pos = *s_end;
        }
        out.extend_from_slice(&a[pos..]);
        out
    }

    #[test]
    fn banded_align_matches_hirschberg_cost_and_reconstructs() {
        let check = ok_check;
        let cases = [
            ("abcdef", "abXYef"),
            ("The quick brown fox jumps over the lazy dog", "The quick red fox leaps over a lazy dog!"),
            (&format!("{}DIFF1{}DIFF2{}", "A".repeat(120), "B".repeat(180), "C".repeat(120)),
             &format!("{}EDIT1{}EDIT2{}", "A".repeat(120), "B".repeat(180), "C".repeat(120))),
            ("日本語のテスト文字列です", "日本語テストの文字列でした"),
        ];
        for (sa, sb) in cases {
            let a: Vec<char> = sa.chars().collect();
            let b: Vec<char> = sb.chars().collect();
            let d = exact_distance(&a, &b, &check).unwrap();
            let spans = edit_spans(&a, &b, &check).unwrap();
            assert_eq!(apply_spans(&a, &b, &spans), b);
            let mut ref_edits = Vec::new();
            align(&a, &b, 0, 0, &mut ref_edits, &check).unwrap();
            assert_eq!(d, ref_edits.len());
        }
    }
}
