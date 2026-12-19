"""Glossary dock controller for inspecting, inserting, and editing glossary terms."""
from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING

from PySide6.QtCore import QObject, QPoint, QSignalBlocker, Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QApplication, QDialog, QDockWidget, QHeaderView, QLabel, QLineEdit, QMenu,
    QPushButton, QTableWidget, QTableWidgetItem,
)

from autolingua2.ir.glossary import (
    DirectedTerm, Glossary, GlossaryTerm, PARTS_OF_SPEECH, TermSide,
    glossary_chain, orient_term,
)
from autolingua2.ir.glossary_match import GlossaryMatch, find_glossary_matches
from autolingua2.ui.dialogs.base import require_child
from autolingua2.ui.dialogs.glossary import GlossaryTermDialog, STORAGE_ERRORS
from autolingua2.ui.resources.i18n import tr

if TYPE_CHECKING:
    from autolingua2.ui.main.main_window import MainWindowController

TERM_ID_ROLE = Qt.ItemDataRole.UserRole


class GlossaryDockController(QObject):
    """Manages the glossary dock widget and synchronizes matches with editSource."""

    def __init__(self, host: MainWindowController) -> None:
        super().__init__(host.window)
        self.host = host
        self.dock = require_child(host.window, QDockWidget, "dockGlossary")
        self.action = require_child(host.window, QAction, "actionToggleGlossaryDock")
        self.label_name = require_child(host.window, QLabel, "labelGlossaryDockName")
        self.button_add = require_child(host.window, QPushButton, "buttonGlossaryDockAdd")
        self.button_manage = require_child(host.window, QPushButton, "buttonGlossaryDockManage")
        self.button_matched = require_child(host.window, QPushButton, "buttonGlossaryFilterMatched")
        self.button_all = require_child(host.window, QPushButton, "buttonGlossaryFilterAll")
        self.edit_search = require_child(host.window, QLineEdit, "editGlossarySearch")
        self.table = require_child(host.window, QTableWidget, "tableGlossaryDock")
        self.label_detail_header = require_child(host.window, QLabel, "labelGlossaryDetailHeader")
        self.label_detail_meta = require_child(host.window, QLabel, "labelGlossaryDetailMeta")
        self.button_insert = require_child(host.window, QPushButton, "buttonGlossaryInsert")
        self.button_edit = require_child(host.window, QPushButton, "buttonGlossaryEdit")

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        self.table.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)

        self.workspace_visible = True
        self._in_workspace = False
        self._changing_visibility = False
        self._terms: list[DirectedTerm] = []
        self._terms_by_id: dict[str, DirectedTerm] = {}
        self._glossary_names: dict[str, str] = {}
        self._current_glossary: Glossary | None = None
        self._root_languages: tuple[str, str] | None = None
        self._matches: tuple[GlossaryMatch, ...] = ()
        self._matched_term_ids: dict[str, None] = {}

        self.action.triggered.connect(self._on_action_toggled)
        self.dock.toggleViewAction().toggled.connect(self._on_dock_toggled)
        self.button_add.clicked.connect(lambda: self.open_add_term_dialog())
        self.button_manage.clicked.connect(lambda: self.host.open_settings("glossary"))
        self.button_matched.toggled.connect(lambda checked: self._rebuild_table() if checked else None)
        self.button_all.toggled.connect(lambda checked: self._rebuild_table() if checked else None)
        self.edit_search.textChanged.connect(self._rebuild_table)
        self.table.itemSelectionChanged.connect(self._update_detail)
        self.table.cellDoubleClicked.connect(lambda _row, _col: self._insert_selected_translation())
        self.table.customContextMenuRequested.connect(self._show_table_menu)
        self.button_insert.clicked.connect(self._insert_selected_translation)
        self.button_edit.clicked.connect(self._edit_selected_term)
        self.host.edit_source.term_clicked.connect(self.select_term_by_id)
        self.host.edit_source.add_term_requested.connect(self.open_add_term_dialog)

        self.refresh_glossary_terms()

    def set_workspace_page(self, in_workspace: bool) -> None:
        self._in_workspace = in_workspace
        self._changing_visibility = True
        try:
            if not in_workspace:
                self.dock.setVisible(False)
                self.action.setEnabled(False)
            else:
                self.action.setEnabled(True)
                self.action.setChecked(self.workspace_visible)
                self.dock.setVisible(self.workspace_visible)
        finally:
            self._changing_visibility = False

    def _on_action_toggled(self, checked: bool) -> None:
        if self._in_workspace:
            self.workspace_visible = checked
            self.dock.setVisible(checked)
            if checked:
                self.dock.raise_()

    def _on_dock_toggled(self, visible: bool) -> None:
        if self._changing_visibility or not self._in_workspace:
            return
        self.workspace_visible = visible
        self.action.setChecked(visible)

    def refresh_glossary_terms(self) -> None:
        self._terms = []
        self._terms_by_id = {}
        self._glossary_names = {}
        self._current_glossary = None
        self._root_languages = None

        glossary_id = self.host.selected_glossary_id
        if not glossary_id:
            self.label_name.setText(tr("MainWindow", "用語集：なし"))
            self.button_add.setEnabled(False)
            self.refresh_source_matches()
            return

        try:
            chain = glossary_chain(self.host.glossary_choices, glossary_id)
            self._current_glossary = chain[-1]
            self._root_languages = chain[0].languages
            self._glossary_names = {item.id: item.name for item in chain}
            chain_label = " → ".join(item.name for item in chain)
            src_lang = self.host.project.source_language
            tgt_lang = self.host.project.target_language
            if self._root_languages is None or set(self._root_languages) != {src_lang, tgt_lang} or src_lang == tgt_lang:
                self.label_name.setText(tr("MainWindow", "{name}（言語不一致）").format(name=chain_label))
                self.button_add.setEnabled(False)
            else:
                self.label_name.setText(chain_label)
                self._terms = self.host.glossary_store.effective_terms(
                    self.host.glossary_choices, glossary_id, src_lang, tgt_lang,
                )
                self._terms_by_id = {term.id: term for term in self._terms}
                self.button_add.setEnabled(True)
        except STORAGE_ERRORS as exc:
            self.label_name.setText(tr("MainWindow", "用語集を読み込めません：{error}").format(error=exc))
            self.button_add.setEnabled(False)

        self.refresh_source_matches()

    def refresh_source_matches(self) -> None:
        source_text = self.host.edit_source.toPlainText()
        self._matches = find_glossary_matches(source_text, self._terms)
        self.host.edit_source.set_glossary_matches(self._matches)
        self._matched_term_ids = {match.term.id: None for match in self._matches}
        self.button_matched.setText(tr("MainWindow", "原文に一致 ({count})").format(count=len(self._matched_term_ids)))
        self.button_all.setText(tr("MainWindow", "すべて ({count})").format(count=len(self._terms)))
        self._rebuild_table()

    def _rebuild_table(self) -> None:
        selected_id = self._selected_term_id()
        query = self.edit_search.text().strip().casefold()
        matched_only = self.button_matched.isChecked()

        if matched_only:
            ordered = [self._terms_by_id[tid] for tid in self._matched_term_ids if tid in self._terms_by_id]
        else:
            matched_list = [self._terms_by_id[tid] for tid in self._matched_term_ids if tid in self._terms_by_id]
            others = [term for term in self._terms if term.id not in self._matched_term_ids]
            ordered = matched_list + others

        if query:
            ordered = [term for term in ordered if self._matches_query(term, query)]

        self.table.setRowCount(len(ordered))
        selected_row = -1
        for row, term in enumerate(ordered):
            if term.id == selected_id:
                selected_row = row
            source_item = QTableWidgetItem(term.source)
            source_item.setData(TERM_ID_ROLE, term.id)
            target_item = QTableWidgetItem(term.translation)
            pos_item = QTableWidgetItem(tr("Glossary", term.part_of_speech))
            tooltip = self._term_tooltip(term)
            for item in (source_item, target_item, pos_item):
                item.setToolTip(tooltip)
            self.table.setItem(row, 0, source_item)
            self.table.setItem(row, 1, target_item)
            self.table.setItem(row, 2, pos_item)

        if selected_row >= 0:
            self.table.selectRow(selected_row)
        elif ordered:
            self.table.selectRow(0)
        else:
            self.table.clearSelection()
        self._update_detail()

    @staticmethod
    def _matches_query(term: DirectedTerm, query: str) -> bool:
        haystacks = (term.source, term.translation, *term.variants, *term.target_variants, term.memo)
        return any(query in text.casefold() for text in haystacks if text)

    def _term_tooltip(self, term: DirectedTerm) -> str:
        lines = [f"{term.source} → {term.translation} ({tr('Glossary', term.part_of_speech)})"]
        if term.variants:
            lines.append(tr("MainWindow", "他形態: {variants}").format(variants=", ".join(term.variants)))
        if term.memo.strip():
            lines.append(tr("MainWindow", "メモ: {memo}").format(memo=term.memo.strip()))
        owner = self._glossary_names.get(term.glossary_id, "")
        if owner:
            lines.append(tr("MainWindow", "定義元: {name}").format(name=owner))
        return "\n".join(lines)

    def _selected_term_id(self) -> str | None:
        row = self.table.currentRow()
        if row < 0:
            return None
        item = self.table.item(row, 0)
        if item is None:
            return None
        value = item.data(TERM_ID_ROLE)
        return str(value) if value else None

    def _selected_term(self) -> DirectedTerm | None:
        term_id = self._selected_term_id()
        return self._terms_by_id.get(term_id) if term_id else None

    def _update_detail(self) -> None:
        term = self._selected_term()
        if term is None:
            self.label_detail_header.setText(tr("MainWindow", "用語を選択すると詳細を表示します"))
            self.label_detail_meta.setText("")
            self.button_insert.setEnabled(False)
            self.button_edit.setEnabled(False)
            return

        self.label_detail_header.setText(
            f"{term.source} → {term.translation} ({tr('Glossary', term.part_of_speech)})"
        )
        meta_lines: list[str] = []
        if term.variants:
            meta_lines.append(tr("MainWindow", "他形態: {variants}").format(variants=", ".join(term.variants)))
        if term.memo.strip():
            meta_lines.append(tr("MainWindow", "メモ: {memo}").format(memo=term.memo.strip()))
        owner = self._glossary_names.get(term.glossary_id, "")
        if owner:
            meta_lines.append(tr("MainWindow", "定義元: {name}").format(name=owner))
        self.label_detail_meta.setText("\n".join(meta_lines))
        can_insert = self.host.active_workspace is not None and not self.host.edit_translation.isReadOnly()
        self.button_insert.setEnabled(can_insert)
        self.button_edit.setEnabled(self._current_glossary is not None and self._root_languages is not None)

    def select_term_by_id(self, term_id: str) -> None:
        if self._in_workspace and not self.dock.isVisible():
            self.workspace_visible = True
            self.action.setChecked(True)
            self.dock.setVisible(True)
        self.dock.raise_()

        row = self._find_row_by_term_id(term_id)
        if row < 0:
            with QSignalBlocker(self.button_all), QSignalBlocker(self.edit_search):
                self.button_all.setChecked(True)
                self.edit_search.clear()
            self._rebuild_table()
            row = self._find_row_by_term_id(term_id)
        if row >= 0:
            self.table.selectRow(row)
            item = self.table.item(row, 0)
            if item is not None:
                self.table.scrollToItem(item)

    def _find_row_by_term_id(self, term_id: str) -> int:
        for row in range(self.table.rowCount()):
            item = self.table.item(row, 0)
            if item is not None and item.data(TERM_ID_ROLE) == term_id:
                return row
        return -1

    def _insert_selected_translation(self) -> None:
        term = self._selected_term()
        if term is None or self.host.active_workspace is None or self.host.edit_translation.isReadOnly():
            return
        self.host.edit_translation.textCursor().insertText(term.translation)
        self.host.edit_translation.setFocus()

    def _copy_selected_translation(self) -> None:
        term = self._selected_term()
        if term is None:
            return
        clipboard = QApplication.clipboard()
        if clipboard is not None:
            clipboard.setText(term.translation)

    def _show_table_menu(self, pos: QPoint) -> None:
        term = self._selected_term()
        if term is None:
            return
        menu = QMenu(self.table)
        action_insert = QAction(tr("MainWindow", "訳語を挿入"), menu)
        action_insert.setEnabled(self.host.active_workspace is not None and not self.host.edit_translation.isReadOnly())
        action_insert.triggered.connect(self._insert_selected_translation)
        menu.addAction(action_insert)

        action_copy = QAction(tr("MainWindow", "訳語をコピー"), menu)
        action_copy.triggered.connect(self._copy_selected_translation)
        menu.addAction(action_copy)

        menu.addSeparator()
        action_edit = QAction(tr("MainWindow", "この用語を編集…"), menu)
        action_edit.setEnabled(self._current_glossary is not None and self._root_languages is not None)
        action_edit.triggered.connect(self._edit_selected_term)
        menu.addAction(action_edit)
        menu.exec(self.table.viewport().mapToGlobal(pos))

    def open_add_term_dialog(self, initial_source: str = "") -> None:
        if self._current_glossary is None or self._root_languages is None:
            return
        src_lang = self.host.project.source_language
        if src_lang not in self._root_languages:
            return
        record = GlossaryTerm("", self._current_glossary.id, PARTS_OF_SPEECH[0], TermSide(""), TermSide(""))
        term = orient_term(record, self._root_languages, src_lang)
        if initial_source:
            term = replace(term, source=initial_source)
        dialog = GlossaryTermDialog(self.host.glossary_store, term, self._current_glossary.name, False, self.host.window)
        if initial_source:
            dialog.source.setText(initial_source)
            dialog.translation.setFocus()
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.refresh_glossary_terms()

    def _edit_selected_term(self) -> None:
        term = self._selected_term()
        if term is None or self._current_glossary is None:
            return
        inherited = term.glossary_id != self._current_glossary.id
        target_term = replace(term, term=replace(term.term, id="", glossary_id=self._current_glossary.id)) if inherited else term
        dialog = GlossaryTermDialog(
            self.host.glossary_store, target_term, self._current_glossary.name, inherited, self.host.window,
        )
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.refresh_glossary_terms()
