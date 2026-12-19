use std::path::{Path, PathBuf};
use serde_json::Value;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Rgba {
    pub r: u8,
    pub g: u8,
    pub b: u8,
    pub a: u8,
}

impl Rgba {
    pub const fn new(r: u8, g: u8, b: u8, a: u8) -> Self {
        Self { r, g, b, a }
    }
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct SlintThemeColors {
    pub is_dark: bool,
    pub window_bg: Rgba,
    pub surface_bg: Rgba,
    pub card_bg: Rgba,
    pub border: Rgba,
    pub text_primary: Rgba,
    pub text_secondary: Rgba,
    pub accent: Rgba,
    pub accent_text: Rgba,
    pub success: Rgba,
    pub warning: Rgba,
    pub error: Rgba,
    pub button_bg: Rgba,
    pub button_hover: Rgba,
    pub log_bg: Rgba,
}

impl SlintThemeColors {
    pub const fn default_dark() -> Self {
        Self {
            is_dark: true,
            window_bg: Rgba::new(0x18, 0x18, 0x25, 0xff),
            surface_bg: Rgba::new(0x1e, 0x1e, 0x2e, 0xff),
            card_bg: Rgba::new(0x24, 0x27, 0x3a, 0xff),
            border: Rgba::new(0x45, 0x47, 0x5a, 0xff),
            text_primary: Rgba::new(0xcd, 0xd6, 0xf4, 0xff),
            text_secondary: Rgba::new(0xa6, 0xad, 0xc8, 0xff),
            accent: Rgba::new(0x89, 0xb4, 0xfa, 0xff),
            accent_text: Rgba::new(0x11, 0x11, 0x1b, 0xff),
            success: Rgba::new(0xa6, 0xe3, 0xa1, 0xff),
            warning: Rgba::new(0xf9, 0xe2, 0xaf, 0xff),
            error: Rgba::new(0xf3, 0x8b, 0xa8, 0xff),
            button_bg: Rgba::new(0x31, 0x32, 0x44, 0xff),
            button_hover: Rgba::new(0x45, 0x47, 0x5a, 0xff),
            log_bg: Rgba::new(0x11, 0x11, 0x1b, 0xff),
        }
    }

    pub const fn default_light() -> Self {
        Self {
            is_dark: false,
            window_bg: Rgba::new(0xf3, 0xf4, 0xf6, 0xff),
            surface_bg: Rgba::new(0xff, 0xff, 0xff, 0xff),
            card_bg: Rgba::new(0xf9, 0xfa, 0xfb, 0xff),
            border: Rgba::new(0xd1, 0xd5, 0xdb, 0xff),
            text_primary: Rgba::new(0x11, 0x18, 0x27, 0xff),
            text_secondary: Rgba::new(0x4b, 0x55, 0x63, 0xff),
            accent: Rgba::new(0x00, 0x78, 0xd7, 0xff),
            accent_text: Rgba::new(0xff, 0xff, 0xff, 0xff),
            success: Rgba::new(0x16, 0xa3, 0x4a, 0xff),
            warning: Rgba::new(0xd9, 0x77, 0x06, 0xff),
            error: Rgba::new(0xdc, 0x26, 0x26, 0xff),
            button_bg: Rgba::new(0xe5, 0xe7, 0xeb, 0xff),
            button_hover: Rgba::new(0xd1, 0xd5, 0xdb, 0xff),
            log_bg: Rgba::new(0xf3, 0xf4, 0xf6, 0xff),
        }
    }
}

pub fn parse_hex_color(s: &str) -> Option<Rgba> {
    let hex = s.trim().strip_prefix('#')?;
    match hex.len() {
        6 => {
            let r = u8::from_str_radix(&hex[0..2], 16).ok()?;
            let g = u8::from_str_radix(&hex[2..4], 16).ok()?;
            let b = u8::from_str_radix(&hex[4..6], 16).ok()?;
            Some(Rgba::new(r, g, b, 0xff))
        }
        8 => {
            let r = u8::from_str_radix(&hex[0..2], 16).ok()?;
            let g = u8::from_str_radix(&hex[2..4], 16).ok()?;
            let b = u8::from_str_radix(&hex[4..6], 16).ok()?;
            let a = u8::from_str_radix(&hex[6..8], 16).ok()?;
            Some(Rgba::new(r, g, b, a))
        }
        _ => None,
    }
}

fn has_theme_or_data(dir: &Path) -> bool {
    dir.join("theme").join("themes").is_dir() || dir.join(".data").is_dir()
}

pub fn resolve_project_root(explicit_root: Option<&Path>) -> PathBuf {
    if let Some(root) = explicit_root {
        if has_theme_or_data(root) {
            return root.to_path_buf();
        }
    }

    if let Ok(exe) = std::env::current_exe() {
        if let Some(parent) = exe.parent() {
            if parent
                .file_name()
                .and_then(|s| s.to_str())
                .map(|s| s.eq_ignore_ascii_case("core"))
                .unwrap_or(false)
            {
                if let Some(root) = parent.parent() {
                    if has_theme_or_data(root) {
                        return root.to_path_buf();
                    }
                }
            }
            if has_theme_or_data(parent) {
                return parent.to_path_buf();
            }
        }
    }

    if let Ok(cwd) = std::env::current_dir() {
        if has_theme_or_data(&cwd) {
            return cwd;
        }
    }

    explicit_root
        .map(|p| p.to_path_buf())
        .or_else(|| std::env::current_dir().ok())
        .unwrap_or_else(|| PathBuf::from("."))
}

fn read_configured_theme_id(project_root: &Path) -> String {
    let settings_path = std::env::var_os("AUTOLINGUA_SETTINGS_PATH")
        .filter(|v| !v.is_empty())
        .map(PathBuf::from)
        .unwrap_or_else(|| project_root.join(".data").join("settings.json"));

    let Ok(content) = std::fs::read_to_string(settings_path) else {
        return "system".to_string();
    };
    let Ok(json) = serde_json::from_str::<Value>(&content) else {
        return "system".to_string();
    };

    json.get("ui")
        .and_then(|ui| ui.get("theme"))
        .and_then(|t| t.as_str())
        .map(|s| s.trim())
        .filter(|s| !s.is_empty())
        .unwrap_or("system")
        .to_string()
}

fn read_theme_type(theme_dir: &Path) -> Option<String> {
    let content = std::fs::read_to_string(theme_dir.join("theme.json")).ok()?;
    let json = serde_json::from_str::<Value>(&content).ok()?;
    json.get("type")
        .and_then(|t| t.as_str())
        .map(|s| s.trim().to_ascii_lowercase())
}

fn apply_slint_json(colors: &mut SlintThemeColors, slint_json_path: &Path) {
    let Ok(content) = std::fs::read_to_string(slint_json_path) else {
        return;
    };
    let Ok(Value::Object(map)) = serde_json::from_str::<Value>(&content) else {
        return;
    };

    let apply = |key: &str, target: &mut Rgba| {
        if let Some(val) = map.get(key).and_then(|v| v.as_str()) {
            if let Some(parsed) = parse_hex_color(val) {
                *target = parsed;
            }
        }
    };

    apply("window_bg", &mut colors.window_bg);
    apply("surface_bg", &mut colors.surface_bg);
    apply("card_bg", &mut colors.card_bg);
    apply("border", &mut colors.border);
    apply("text_primary", &mut colors.text_primary);
    apply("text_secondary", &mut colors.text_secondary);
    apply("accent", &mut colors.accent);
    apply("accent_text", &mut colors.accent_text);
    apply("success", &mut colors.success);
    apply("warning", &mut colors.warning);
    apply("error", &mut colors.error);
    apply("button_bg", &mut colors.button_bg);
    apply("button_hover", &mut colors.button_hover);
    apply("log_bg", &mut colors.log_bg);
}

pub fn detect_os_is_dark(fallback_is_dark: bool) -> bool {
    #[cfg(target_os = "windows")]
    {
        use windows_sys::Win32::Foundation::ERROR_SUCCESS;
        use windows_sys::Win32::System::Registry::{HKEY_CURRENT_USER, RRF_RT_REG_DWORD, RegGetValueW};

        let subkey: Vec<u16> = "Software\\Microsoft\\Windows\\CurrentVersion\\Themes\\Personalize\0"
            .encode_utf16()
            .collect();
        let value: Vec<u16> = "AppsUseLightTheme\0".encode_utf16().collect();
        let mut data: u32 = 0;
        let mut size: u32 = std::mem::size_of::<u32>() as u32;
        let status = unsafe {
            RegGetValueW(
                HKEY_CURRENT_USER,
                subkey.as_ptr(),
                value.as_ptr(),
                RRF_RT_REG_DWORD,
                std::ptr::null_mut(),
                (&mut data as *mut u32).cast(),
                &mut size,
            )
        };
        if status == ERROR_SUCCESS {
            return data == 0;
        }
    }
    fallback_is_dark
}

pub fn load_slint_theme(project_root: &Path, system_is_dark: bool) -> SlintThemeColors {
    let configured_id = read_configured_theme_id(project_root);
    let themes_dir = project_root.join("theme").join("themes");

    let (effective_id, is_dark) = if configured_id.eq_ignore_ascii_case("system") {
        let id = if system_is_dark { "dark" } else { "light" };
        (id.to_string(), system_is_dark)
    } else {
        let theme_type = read_theme_type(&themes_dir.join(&configured_id));
        match theme_type.as_deref() {
            Some("system") => {
                let id = if system_is_dark { "dark" } else { "light" };
                (id.to_string(), system_is_dark)
            }
            Some("light") => (configured_id, false),
            _ => (configured_id, true),
        }
    };

    let mut colors = if is_dark {
        SlintThemeColors::default_dark()
    } else {
        SlintThemeColors::default_light()
    };

    apply_slint_json(&mut colors, &themes_dir.join(&effective_id).join("slint.json"));
    colors
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::fs;
    use std::time::{SystemTime, UNIX_EPOCH};

    fn make_temp_dir(name: &str) -> PathBuf {
        let nanos = SystemTime::now()
            .duration_since(UNIX_EPOCH)
            .unwrap()
            .as_nanos();
        let dir = std::env::temp_dir().join(format!("autolingua_theme_test_{name}_{nanos}"));
        fs::create_dir_all(&dir).unwrap();
        dir
    }

    #[test]
    fn test_parse_hex_color() {
        assert_eq!(parse_hex_color("#181825"), Some(Rgba::new(0x18, 0x18, 0x25, 0xff)));
        assert_eq!(parse_hex_color(" #89b4fa80 "), Some(Rgba::new(0x89, 0xb4, 0xfa, 0x80)));
        assert_eq!(parse_hex_color("181825"), None);
        assert_eq!(parse_hex_color("#12345"), None);
        assert_eq!(parse_hex_color("#zzzzzz"), None);
    }

    #[test]
    fn test_system_theme_selects_dark_or_light_by_os() {
        let root = make_temp_dir("system");
        fs::create_dir_all(root.join(".data")).unwrap();
        fs::create_dir_all(root.join("theme/themes/dark")).unwrap();
        fs::create_dir_all(root.join("theme/themes/light")).unwrap();
        fs::write(root.join(".data/settings.json"), r#"{"ui":{"theme":"system"}}"#).unwrap();
        fs::write(root.join("theme/themes/dark/slint.json"), r##"{"accent":"#123456"}"##).unwrap();
        fs::write(root.join("theme/themes/light/slint.json"), r##"{"accent":"#abcdef"}"##).unwrap();

        let dark = load_slint_theme(&root, true);
        assert!(dark.is_dark);
        assert_eq!(dark.accent, Rgba::new(0x12, 0x34, 0x56, 0xff));

        let light = load_slint_theme(&root, false);
        assert!(!light.is_dark);
        assert_eq!(light.accent, Rgba::new(0xab, 0xcd, 0xef, 0xff));

        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn test_custom_theme_fallback_and_partial_override() {
        let root = make_temp_dir("custom");
        fs::create_dir_all(root.join(".data")).unwrap();
        fs::create_dir_all(root.join("theme/themes/mytheme")).unwrap();
        fs::write(root.join(".data/settings.json"), r#"{"ui":{"theme":"mytheme"}}"#).unwrap();
        fs::write(root.join("theme/themes/mytheme/theme.json"), r#"{"id":"mytheme","type":"light"}"#).unwrap();
        fs::write(root.join("theme/themes/mytheme/slint.json"), r##"{"window_bg":"#112233","bad":"nothex"}"##).unwrap();

        let theme = load_slint_theme(&root, true);
        assert!(!theme.is_dark);
        assert_eq!(theme.window_bg, Rgba::new(0x11, 0x22, 0x33, 0xff));
        assert_eq!(theme.surface_bg, SlintThemeColors::default_light().surface_bg);

        let _ = fs::remove_dir_all(&root);
    }
}
