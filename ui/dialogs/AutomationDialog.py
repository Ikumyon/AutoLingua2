# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AutomationDialog.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QLabel,
    QLineEdit, QListWidget, QListWidgetItem, QPlainTextEdit,
    QPushButton, QSizePolicy, QSpacerItem, QSplitter,
    QTabWidget, QVBoxLayout, QWidget)

from autolingua2.ui.components.script_editor import ScriptEditor
from autolingua2.ui.components.search_bar import SearchBar

class Ui_AutomationDialog(object):
    def setupUi(self, AutomationDialog):
        if not AutomationDialog.objectName():
            AutomationDialog.setObjectName(u"AutomationDialog")
        AutomationDialog.setMinimumSize(QSize(760, 560))
        self.layoutMain = QVBoxLayout(AutomationDialog)
        self.layoutMain.setObjectName(u"layoutMain")
        self.layoutGuideHeader = QHBoxLayout()
        self.layoutGuideHeader.setObjectName(u"layoutGuideHeader")
        self.spacerGuideHeader = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutGuideHeader.addItem(self.spacerGuideHeader)

        self.buttonGuideReference = QPushButton(AutomationDialog)
        self.buttonGuideReference.setObjectName(u"buttonGuideReference")
        self.buttonGuideReference.setAutoDefault(False)
        self.buttonGuideReference.setProperty(u"guidePage", u"script-reference")

        self.layoutGuideHeader.addWidget(self.buttonGuideReference)

        self.buttonGuideAutomation = QPushButton(AutomationDialog)
        self.buttonGuideAutomation.setObjectName(u"buttonGuideAutomation")
        self.buttonGuideAutomation.setAutoDefault(False)

        self.layoutGuideHeader.addWidget(self.buttonGuideAutomation)


        self.layoutMain.addLayout(self.layoutGuideHeader)

        self.automationTabs = QTabWidget(AutomationDialog)
        self.automationTabs.setObjectName(u"automationTabs")
        self.tabProcess = QWidget()
        self.tabProcess.setObjectName(u"tabProcess")
        self.layoutProcess = QVBoxLayout(self.tabProcess)
        self.layoutProcess.setObjectName(u"layoutProcess")
        self.layoutFiles = QHBoxLayout()
        self.layoutFiles.setObjectName(u"layoutFiles")
        self.buttonNew = QPushButton(self.tabProcess)
        self.buttonNew.setObjectName(u"buttonNew")

        self.layoutFiles.addWidget(self.buttonNew)

        self.buttonOpen = QPushButton(self.tabProcess)
        self.buttonOpen.setObjectName(u"buttonOpen")

        self.layoutFiles.addWidget(self.buttonOpen)

        self.buttonSave = QPushButton(self.tabProcess)
        self.buttonSave.setObjectName(u"buttonSave")

        self.layoutFiles.addWidget(self.buttonSave)

        self.buttonSaveAs = QPushButton(self.tabProcess)
        self.buttonSaveAs.setObjectName(u"buttonSaveAs")

        self.layoutFiles.addWidget(self.buttonSaveAs)


        self.layoutProcess.addLayout(self.layoutFiles)

        self.labelFile = QLabel(self.tabProcess)
        self.labelFile.setObjectName(u"labelFile")
        self.labelFile.setTextFormat(Qt.PlainText)

        self.layoutProcess.addWidget(self.labelFile)

        self.layoutSearch = QHBoxLayout()
        self.layoutSearch.setSpacing(6)
        self.layoutSearch.setObjectName(u"layoutSearch")
        self.searchBar = SearchBar(self.tabProcess)
        self.searchBar.setObjectName(u"searchBar")

        self.layoutSearch.addWidget(self.searchBar)

        self.buttonSearchPrevious = QPushButton(self.tabProcess)
        self.buttonSearchPrevious.setObjectName(u"buttonSearchPrevious")

        self.layoutSearch.addWidget(self.buttonSearchPrevious)

        self.buttonSearchNext = QPushButton(self.tabProcess)
        self.buttonSearchNext.setObjectName(u"buttonSearchNext")

        self.layoutSearch.addWidget(self.buttonSearchNext)


        self.layoutProcess.addLayout(self.layoutSearch)

        self.replacePanel = QWidget(self.tabProcess)
        self.replacePanel.setObjectName(u"replacePanel")
        self.layoutReplace = QHBoxLayout(self.replacePanel)
        self.layoutReplace.setObjectName(u"layoutReplace")
        self.layoutReplace.setContentsMargins(0, 0, 0, 0)
        self.editReplace = QLineEdit(self.replacePanel)
        self.editReplace.setObjectName(u"editReplace")

        self.layoutReplace.addWidget(self.editReplace)

        self.buttonReplace = QPushButton(self.replacePanel)
        self.buttonReplace.setObjectName(u"buttonReplace")

        self.layoutReplace.addWidget(self.buttonReplace)

        self.buttonReplaceAll = QPushButton(self.replacePanel)
        self.buttonReplaceAll.setObjectName(u"buttonReplaceAll")

        self.layoutReplace.addWidget(self.buttonReplaceAll)


        self.layoutProcess.addWidget(self.replacePanel)

        self.labelSearchResult = QLabel(self.tabProcess)
        self.labelSearchResult.setObjectName(u"labelSearchResult")
        self.labelSearchResult.setTextFormat(Qt.PlainText)
        self.labelSearchResult.setWordWrap(True)

        self.layoutProcess.addWidget(self.labelSearchResult)

        self.editScript = ScriptEditor(self.tabProcess)
        self.editScript.setObjectName(u"editScript")
        self.editScript.setLineWrapMode(QPlainTextEdit.NoWrap)

        self.layoutProcess.addWidget(self.editScript)

        self.labelExecution = QLabel(self.tabProcess)
        self.labelExecution.setObjectName(u"labelExecution")
        self.labelExecution.setTextFormat(Qt.PlainText)
        self.labelExecution.setWordWrap(True)

        self.layoutProcess.addWidget(self.labelExecution)

        self.labelState = QLabel(self.tabProcess)
        self.labelState.setObjectName(u"labelState")
        self.labelState.setTextFormat(Qt.PlainText)

        self.layoutProcess.addWidget(self.labelState)

        self.editLog = QPlainTextEdit(self.tabProcess)
        self.editLog.setObjectName(u"editLog")
        self.editLog.setReadOnly(True)
        self.editLog.setMaximumHeight(130)

        self.layoutProcess.addWidget(self.editLog)

        self.layoutActions = QHBoxLayout()
        self.layoutActions.setObjectName(u"layoutActions")
        self.buttonStart = QPushButton(self.tabProcess)
        self.buttonStart.setObjectName(u"buttonStart")

        self.layoutActions.addWidget(self.buttonStart)

        self.buttonStop = QPushButton(self.tabProcess)
        self.buttonStop.setObjectName(u"buttonStop")
        self.buttonStop.setEnabled(False)

        self.layoutActions.addWidget(self.buttonStop)

        self.spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutActions.addItem(self.spacer)

        self.labelCursorPosition = QLabel(self.tabProcess)
        self.labelCursorPosition.setObjectName(u"labelCursorPosition")

        self.layoutActions.addWidget(self.labelCursorPosition)

        self.buttonClose = QPushButton(self.tabProcess)
        self.buttonClose.setObjectName(u"buttonClose")

        self.layoutActions.addWidget(self.buttonClose)


        self.layoutProcess.addLayout(self.layoutActions)

        self.automationTabs.addTab(self.tabProcess, "")
        self.tabTriggers = QWidget()
        self.tabTriggers.setObjectName(u"tabTriggers")
        self.layoutTriggers = QVBoxLayout(self.tabTriggers)
        self.layoutTriggers.setObjectName(u"layoutTriggers")
        self.layoutTriggerControls = QHBoxLayout()
        self.layoutTriggerControls.setObjectName(u"layoutTriggerControls")
        self.buttonTriggerAdd = QPushButton(self.tabTriggers)
        self.buttonTriggerAdd.setObjectName(u"buttonTriggerAdd")
        self.buttonTriggerAdd.setAutoDefault(False)

        self.layoutTriggerControls.addWidget(self.buttonTriggerAdd)

        self.buttonTriggerDelete = QPushButton(self.tabTriggers)
        self.buttonTriggerDelete.setObjectName(u"buttonTriggerDelete")
        self.buttonTriggerDelete.setAutoDefault(False)

        self.layoutTriggerControls.addWidget(self.buttonTriggerDelete)

        self.spacerTriggerControls = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutTriggerControls.addItem(self.spacerTriggerControls)


        self.layoutTriggers.addLayout(self.layoutTriggerControls)

        self.splitterTriggers = QSplitter(self.tabTriggers)
        self.splitterTriggers.setObjectName(u"splitterTriggers")
        self.splitterTriggers.setOrientation(Qt.Horizontal)
        self.listTriggers = QListWidget(self.splitterTriggers)
        self.listTriggers.setObjectName(u"listTriggers")
        self.listTriggers.setMinimumSize(QSize(180, 0))
        self.splitterTriggers.addWidget(self.listTriggers)
        self.triggerDetails = QWidget(self.splitterTriggers)
        self.triggerDetails.setObjectName(u"triggerDetails")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(1)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.triggerDetails.sizePolicy().hasHeightForWidth())
        self.triggerDetails.setSizePolicy(sizePolicy)
        self.layoutTriggerDetails = QVBoxLayout(self.triggerDetails)
        self.layoutTriggerDetails.setObjectName(u"layoutTriggerDetails")
        self.layoutTriggerDetails.setContentsMargins(0, 0, 0, 0)
        self.labelTriggerName = QLabel(self.triggerDetails)
        self.labelTriggerName.setObjectName(u"labelTriggerName")

        self.layoutTriggerDetails.addWidget(self.labelTriggerName)

        self.editTriggerName = QLineEdit(self.triggerDetails)
        self.editTriggerName.setObjectName(u"editTriggerName")

        self.layoutTriggerDetails.addWidget(self.editTriggerName)

        self.editTriggerScript = ScriptEditor(self.triggerDetails)
        self.editTriggerScript.setObjectName(u"editTriggerScript")
        self.editTriggerScript.setLineWrapMode(QPlainTextEdit.NoWrap)
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(1)
        sizePolicy1.setHeightForWidth(self.editTriggerScript.sizePolicy().hasHeightForWidth())
        self.editTriggerScript.setSizePolicy(sizePolicy1)

        self.layoutTriggerDetails.addWidget(self.editTriggerScript)

        self.layoutTriggerTools = QHBoxLayout()
        self.layoutTriggerTools.setObjectName(u"layoutTriggerTools")
        self.buttonTriggerPath = QPushButton(self.triggerDetails)
        self.buttonTriggerPath.setObjectName(u"buttonTriggerPath")
        self.buttonTriggerPath.setAutoDefault(False)

        self.layoutTriggerTools.addWidget(self.buttonTriggerPath)

        self.buttonTriggerHelp = QPushButton(self.triggerDetails)
        self.buttonTriggerHelp.setObjectName(u"buttonTriggerHelp")
        self.buttonTriggerHelp.setAutoDefault(False)

        self.layoutTriggerTools.addWidget(self.buttonTriggerHelp)


        self.layoutTriggerDetails.addLayout(self.layoutTriggerTools)

        self.layoutTriggerSave = QHBoxLayout()
        self.layoutTriggerSave.setObjectName(u"layoutTriggerSave")
        self.buttonTriggerCheck = QPushButton(self.triggerDetails)
        self.buttonTriggerCheck.setObjectName(u"buttonTriggerCheck")
        self.buttonTriggerCheck.setAutoDefault(False)

        self.layoutTriggerSave.addWidget(self.buttonTriggerCheck)

        self.buttonTriggerSave = QPushButton(self.triggerDetails)
        self.buttonTriggerSave.setObjectName(u"buttonTriggerSave")
        self.buttonTriggerSave.setAutoDefault(False)

        self.layoutTriggerSave.addWidget(self.buttonTriggerSave)


        self.layoutTriggerDetails.addLayout(self.layoutTriggerSave)

        self.splitterTriggers.addWidget(self.triggerDetails)

        self.layoutTriggers.addWidget(self.splitterTriggers)

        self.labelTriggerStatus = QLabel(self.tabTriggers)
        self.labelTriggerStatus.setObjectName(u"labelTriggerStatus")
        self.labelTriggerStatus.setTextFormat(Qt.PlainText)

        self.layoutTriggers.addWidget(self.labelTriggerStatus)

        self.editTriggerLog = QPlainTextEdit(self.tabTriggers)
        self.editTriggerLog.setObjectName(u"editTriggerLog")
        self.editTriggerLog.setReadOnly(True)
        self.editTriggerLog.setMaximumBlockCount(1000)
        self.editTriggerLog.setMaximumHeight(120)

        self.layoutTriggers.addWidget(self.editTriggerLog)

        self.layoutTriggerClose = QHBoxLayout()
        self.layoutTriggerClose.setObjectName(u"layoutTriggerClose")
        self.spacerTriggerClose = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutTriggerClose.addItem(self.spacerTriggerClose)

        self.buttonTriggerClose = QPushButton(self.tabTriggers)
        self.buttonTriggerClose.setObjectName(u"buttonTriggerClose")
        self.buttonTriggerClose.setAutoDefault(False)

        self.layoutTriggerClose.addWidget(self.buttonTriggerClose)


        self.layoutTriggers.addLayout(self.layoutTriggerClose)

        self.automationTabs.addTab(self.tabTriggers, "")

        self.layoutMain.addWidget(self.automationTabs)

#if QT_CONFIG(shortcut)
        self.labelTriggerName.setBuddy(self.editTriggerName)
#endif // QT_CONFIG(shortcut)

        self.retranslateUi(AutomationDialog)

        QMetaObject.connectSlotsByName(AutomationDialog)
    # setupUi

    def retranslateUi(self, AutomationDialog):
        AutomationDialog.setWindowTitle(QCoreApplication.translate("AutomationDialog", u"\u81ea\u52d5\u5316\u30b9\u30af\u30ea\u30d7\u30c8", None))
        self.buttonGuideReference.setText(QCoreApplication.translate("AutomationDialog", u"\u8a00\u8a9e\u30ea\u30d5\u30a1\u30ec\u30f3\u30b9", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideReference.setToolTip(QCoreApplication.translate("AutomationDialog", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.buttonGuideAutomation.setText(QCoreApplication.translate("AutomationDialog", u"\u3053\u306e\u30bf\u30d6\u306e\u30ac\u30a4\u30c9", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideAutomation.setToolTip(QCoreApplication.translate("AutomationDialog", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.buttonNew.setText(QCoreApplication.translate("AutomationDialog", u"\u65b0\u898f", None))
        self.buttonOpen.setText(QCoreApplication.translate("AutomationDialog", u"\u958b\u304f", None))
        self.buttonSave.setText(QCoreApplication.translate("AutomationDialog", u"\u4fdd\u5b58", None))
        self.buttonSaveAs.setText(QCoreApplication.translate("AutomationDialog", u"\u540d\u524d\u3092\u4ed8\u3051\u3066\u4fdd\u5b58", None))
        self.labelFile.setText(QCoreApplication.translate("AutomationDialog", u"\u672a\u4fdd\u5b58", None))
        self.searchBar.setProperty(u"placeholderText", QCoreApplication.translate("AutomationDialog", u"\u30b9\u30af\u30ea\u30d7\u30c8\u672c\u6587\u3092\u691c\u7d22", None))
        self.buttonSearchPrevious.setText("")
#if QT_CONFIG(accessibility)
        self.buttonSearchPrevious.setAccessibleName(QCoreApplication.translate("AutomationDialog", u"\u524d\u306e\u4e00\u81f4\u7b87\u6240", None))
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(tooltip)
        self.buttonSearchPrevious.setToolTip(QCoreApplication.translate("AutomationDialog", u"\u524d\u306e\u4e00\u81f4\u7b87\u6240", None))
#endif // QT_CONFIG(tooltip)
        self.buttonSearchNext.setText("")
#if QT_CONFIG(accessibility)
        self.buttonSearchNext.setAccessibleName(QCoreApplication.translate("AutomationDialog", u"\u6b21\u306e\u4e00\u81f4\u7b87\u6240", None))
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(tooltip)
        self.buttonSearchNext.setToolTip(QCoreApplication.translate("AutomationDialog", u"\u6b21\u306e\u4e00\u81f4\u7b87\u6240", None))
#endif // QT_CONFIG(tooltip)
        self.editReplace.setPlaceholderText(QCoreApplication.translate("AutomationDialog", u"\u7f6e\u63db\u5f8c\u306e\u6587\u5b57\u5217", None))
        self.buttonReplace.setText(QCoreApplication.translate("AutomationDialog", u"\u7f6e\u63db", None))
        self.buttonReplaceAll.setText(QCoreApplication.translate("AutomationDialog", u"\u3059\u3079\u3066\u7f6e\u63db", None))
        self.labelSearchResult.setText(QCoreApplication.translate("AutomationDialog", u"\u691c\u7d22\u6587\u5b57\u5217\u3092\u5165\u529b\u3057\u3066\u304f\u3060\u3055\u3044", None))
        self.labelExecution.setText("")
        self.labelState.setText(QCoreApplication.translate("AutomationDialog", u"\u5f85\u6a5f\u4e2d", None))
        self.buttonStart.setText(QCoreApplication.translate("AutomationDialog", u"\u958b\u59cb", None))
        self.buttonStop.setText(QCoreApplication.translate("AutomationDialog", u"\u505c\u6b62", None))
        self.labelCursorPosition.setText(QCoreApplication.translate("AutomationDialog", u"\u884c 1 / \u51681\u884c\u30fb\u5217 1", None))
        self.buttonClose.setText(QCoreApplication.translate("AutomationDialog", u"\u9589\u3058\u308b", None))
        self.automationTabs.setTabText(self.automationTabs.indexOf(self.tabProcess), QCoreApplication.translate("AutomationDialog", u"\u51e6\u7406", None))
        self.buttonTriggerAdd.setText(QCoreApplication.translate("AutomationDialog", u"\u8ffd\u52a0", None))
        self.buttonTriggerDelete.setText(QCoreApplication.translate("AutomationDialog", u"\u524a\u9664", None))
        self.labelTriggerName.setText(QCoreApplication.translate("AutomationDialog", u"\u540d\u524d", None))
        self.buttonTriggerPath.setText(QCoreApplication.translate("AutomationDialog", u"\u30d1\u30b9\u3092\u633f\u5165\u2026", None))
        self.buttonTriggerHelp.setText(QCoreApplication.translate("AutomationDialog", u"\u69cb\u6587\u30d8\u30eb\u30d7", None))
        self.buttonTriggerCheck.setText(QCoreApplication.translate("AutomationDialog", u"\u69cb\u6587\u30c1\u30a7\u30c3\u30af", None))
        self.buttonTriggerSave.setText(QCoreApplication.translate("AutomationDialog", u"\u4fdd\u5b58\u3057\u3066\u53cd\u6620", None))
        self.labelTriggerStatus.setText(QCoreApplication.translate("AutomationDialog", u"\u30c8\u30ea\u30ac\u30fc\u672a\u767b\u9332", None))
        self.buttonTriggerClose.setText(QCoreApplication.translate("AutomationDialog", u"\u9589\u3058\u308b", None))
        self.automationTabs.setTabText(self.automationTabs.indexOf(self.tabTriggers), QCoreApplication.translate("AutomationDialog", u"\u30c8\u30ea\u30ac\u30fc", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_AutomationDialog
