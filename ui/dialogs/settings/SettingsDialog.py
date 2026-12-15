# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SettingsDialog.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QAbstractItemView, QApplication, QDialog,
    QDialogButtonBox, QHBoxLayout, QHeaderView, QLabel,
    QPushButton, QSizePolicy, QSpacerItem, QSplitter,
    QStackedWidget, QTreeWidget, QTreeWidgetItem, QVBoxLayout,
    QWidget)

class Ui_SettingsDialog(object):
    def setupUi(self, SettingsDialog):
        if not SettingsDialog.objectName():
            SettingsDialog.setObjectName(u"SettingsDialog")
        SettingsDialog.resize(960, 640)
        self.layoutRoot = QVBoxLayout(SettingsDialog)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.splitterSettings = QSplitter(SettingsDialog)
        self.splitterSettings.setObjectName(u"splitterSettings")
        self.splitterSettings.setOrientation(Qt.Orientation.Horizontal)
        self.treeCategories = QTreeWidget(self.splitterSettings)
        self.treeCategories.setObjectName(u"treeCategories")
        self.treeCategories.setMinimumSize(QSize(230, 0))
        self.treeCategories.setHeaderHidden(True)
        self.treeCategories.setStyleSheet(u"QTreeWidget#treeCategories { font-size: 14px; }\n"
"QTreeWidget#treeCategories::item { height: 36px; }")
        self.treeCategories.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.treeCategories.setSelectionMode(QAbstractItemView.SingleSelection)
        self.splitterSettings.addWidget(self.treeCategories)
        self.widgetSettingsContent = QWidget(self.splitterSettings)
        self.widgetSettingsContent.setObjectName(u"widgetSettingsContent")
        self.layoutSettingsContent = QVBoxLayout(self.widgetSettingsContent)
        self.layoutSettingsContent.setObjectName(u"layoutSettingsContent")
        self.layoutSettingsContent.setContentsMargins(12, 0, 0, 0)
        self.layoutGuideHeader = QHBoxLayout()
        self.layoutGuideHeader.setObjectName(u"layoutGuideHeader")
        self.labelCategoryTitle = QLabel(self.widgetSettingsContent)
        self.labelCategoryTitle.setObjectName(u"labelCategoryTitle")
        font = QFont()
        font.setPointSize(13)
        font.setBold(True)
        self.labelCategoryTitle.setFont(font)

        self.layoutGuideHeader.addWidget(self.labelCategoryTitle)

        self.spacerGuideHeader = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutGuideHeader.addItem(self.spacerGuideHeader)

        self.buttonGuideResources = QPushButton(self.widgetSettingsContent)
        self.buttonGuideResources.setObjectName(u"buttonGuideResources")
        self.buttonGuideResources.setAutoDefault(False)
        self.buttonGuideResources.setVisible(False)
        self.buttonGuideResources.setProperty(u"guidePage", u"mcp-resources")

        self.layoutGuideHeader.addWidget(self.buttonGuideResources)

        self.buttonGuideSettings = QPushButton(self.widgetSettingsContent)
        self.buttonGuideSettings.setObjectName(u"buttonGuideSettings")
        self.buttonGuideSettings.setAutoDefault(False)

        self.layoutGuideHeader.addWidget(self.buttonGuideSettings)


        self.layoutSettingsContent.addLayout(self.layoutGuideHeader)

        self.stackSettings = QStackedWidget(self.widgetSettingsContent)
        self.stackSettings.setObjectName(u"stackSettings")
        self.pageGeneral = QWidget()
        self.pageGeneral.setObjectName(u"pageGeneral")
        self.layoutPageGeneral = QVBoxLayout(self.pageGeneral)
        self.layoutPageGeneral.setObjectName(u"layoutPageGeneral")
        self.layoutPageGeneral.setContentsMargins(0, 0, 0, 0)
        self.stackSettings.addWidget(self.pageGeneral)
        self.pageAI = QWidget()
        self.pageAI.setObjectName(u"pageAI")
        self.layoutPageAI = QVBoxLayout(self.pageAI)
        self.layoutPageAI.setObjectName(u"layoutPageAI")
        self.layoutPageAI.setContentsMargins(0, 0, 0, 0)
        self.stackSettings.addWidget(self.pageAI)
        self.pageTone = QWidget()
        self.pageTone.setObjectName(u"pageTone")
        self.layoutPageTone = QVBoxLayout(self.pageTone)
        self.layoutPageTone.setObjectName(u"layoutPageTone")
        self.layoutPageTone.setContentsMargins(0, 0, 0, 0)
        self.stackSettings.addWidget(self.pageTone)
        self.pageFile = QWidget()
        self.pageFile.setObjectName(u"pageFile")
        self.layoutPageFile = QVBoxLayout(self.pageFile)
        self.layoutPageFile.setObjectName(u"layoutPageFile")
        self.layoutPageFile.setContentsMargins(0, 0, 0, 0)
        self.stackSettings.addWidget(self.pageFile)
        self.pageDisplay = QWidget()
        self.pageDisplay.setObjectName(u"pageDisplay")
        self.layoutPageDisplay = QVBoxLayout(self.pageDisplay)
        self.layoutPageDisplay.setObjectName(u"layoutPageDisplay")
        self.layoutPageDisplay.setContentsMargins(0, 0, 0, 0)
        self.stackSettings.addWidget(self.pageDisplay)
        self.pageFilterRules = QWidget()
        self.pageFilterRules.setObjectName(u"pageFilterRules")
        self.layoutPageFilterRules = QVBoxLayout(self.pageFilterRules)
        self.layoutPageFilterRules.setObjectName(u"layoutPageFilterRules")
        self.layoutPageFilterRules.setContentsMargins(0, 0, 0, 0)
        self.stackSettings.addWidget(self.pageFilterRules)
        self.pageGlossary = QWidget()
        self.pageGlossary.setObjectName(u"pageGlossary")
        self.layoutPageGlossary = QVBoxLayout(self.pageGlossary)
        self.layoutPageGlossary.setObjectName(u"layoutPageGlossary")
        self.layoutPageGlossary.setContentsMargins(0, 0, 0, 0)
        self.stackSettings.addWidget(self.pageGlossary)
        self.pageInput = QWidget()
        self.pageInput.setObjectName(u"pageInput")
        self.layoutPageInput = QVBoxLayout(self.pageInput)
        self.layoutPageInput.setObjectName(u"layoutPageInput")
        self.layoutPageInput.setContentsMargins(0, 0, 0, 0)
        self.stackSettings.addWidget(self.pageInput)
        self.pageTranslation = QWidget()
        self.pageTranslation.setObjectName(u"pageTranslation")
        self.layoutPageTranslation = QVBoxLayout(self.pageTranslation)
        self.layoutPageTranslation.setObjectName(u"layoutPageTranslation")
        self.layoutPageTranslation.setContentsMargins(0, 0, 0, 0)
        self.stackSettings.addWidget(self.pageTranslation)
        self.pageSourceWatch = QWidget()
        self.pageSourceWatch.setObjectName(u"pageSourceWatch")
        self.layoutPageSourceWatch = QVBoxLayout(self.pageSourceWatch)
        self.layoutPageSourceWatch.setObjectName(u"layoutPageSourceWatch")
        self.layoutPageSourceWatch.setContentsMargins(0, 0, 0, 0)
        self.stackSettings.addWidget(self.pageSourceWatch)
        self.pagePlugins = QWidget()
        self.pagePlugins.setObjectName(u"pagePlugins")
        self.layoutPagePlugins = QVBoxLayout(self.pagePlugins)
        self.layoutPagePlugins.setObjectName(u"layoutPagePlugins")
        self.labelPluginSettingsHelp = QLabel(self.pagePlugins)
        self.labelPluginSettingsHelp.setObjectName(u"labelPluginSettingsHelp")
        self.labelPluginSettingsHelp.setWordWrap(True)

        self.layoutPagePlugins.addWidget(self.labelPluginSettingsHelp)

        self.spacerPluginsBottom = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutPagePlugins.addItem(self.spacerPluginsBottom)

        self.stackSettings.addWidget(self.pagePlugins)

        self.layoutSettingsContent.addWidget(self.stackSettings)

        self.splitterSettings.addWidget(self.widgetSettingsContent)

        self.layoutRoot.addWidget(self.splitterSettings)

        self.buttonBox = QDialogButtonBox(SettingsDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Apply|QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Save)

        self.layoutRoot.addWidget(self.buttonBox)


        self.retranslateUi(SettingsDialog)
        self.buttonBox.accepted.connect(SettingsDialog.accept)
        self.buttonBox.rejected.connect(SettingsDialog.reject)

        self.stackSettings.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(SettingsDialog)
    # setupUi

    def retranslateUi(self, SettingsDialog):
        SettingsDialog.setWindowTitle(QCoreApplication.translate("SettingsDialog", u"\u8a2d\u5b9a", None))
        ___qtreewidgetitem = self.treeCategories.headerItem()
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("SettingsDialog", u"\u8a2d\u5b9a\u9805\u76ee", None))
        self.labelCategoryTitle.setText(QCoreApplication.translate("SettingsDialog", u"\u30a2\u30d7\u30ea", None))
        self.buttonGuideResources.setText(QCoreApplication.translate("SettingsDialog", u"\u5916\u90e8\u8cc7\u6599\u306e\u30ac\u30a4\u30c9", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideResources.setToolTip(QCoreApplication.translate("SettingsDialog", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.buttonGuideSettings.setText(QCoreApplication.translate("SettingsDialog", u"\u3053\u306e\u8a2d\u5b9a\u306e\u30ac\u30a4\u30c9", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideSettings.setToolTip(QCoreApplication.translate("SettingsDialog", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.labelPluginSettingsHelp.setText(QCoreApplication.translate("SettingsDialog", u"\u5de6\u306e\u30c4\u30ea\u30fc\u304b\u3089\u30d7\u30e9\u30b0\u30a4\u30f3\u3092\u9078\u629e\u3057\u3066\u304f\u3060\u3055\u3044\u3002", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SettingsDialog
