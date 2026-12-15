# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GlossaryPage.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSplitter, QTableWidget, QTableWidgetItem,
    QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget)

from autolingua2.ui.components.drop_zone import DropZone

class Ui_SettingsGlossaryPage(object):
    def setupUi(self, SettingsGlossaryPage):
        if not SettingsGlossaryPage.objectName():
            SettingsGlossaryPage.setObjectName(u"SettingsGlossaryPage")
        SettingsGlossaryPage.resize(651, 380)
        self.layoutGlossary = QVBoxLayout(SettingsGlossaryPage)
        self.layoutGlossary.setObjectName(u"layoutGlossary")
        self.layoutGame = QHBoxLayout()
        self.layoutGame.setObjectName(u"layoutGame")
        self.labelGame = QLabel(SettingsGlossaryPage)
        self.labelGame.setObjectName(u"labelGame")

        self.layoutGame.addWidget(self.labelGame)

        self.comboGlossaryGame = QComboBox(SettingsGlossaryPage)
        self.comboGlossaryGame.setObjectName(u"comboGlossaryGame")

        self.layoutGame.addWidget(self.comboGlossaryGame)


        self.layoutGlossary.addLayout(self.layoutGame)

        self.splitterGlossary = QSplitter(SettingsGlossaryPage)
        self.splitterGlossary.setObjectName(u"splitterGlossary")
        self.splitterGlossary.setOrientation(Qt.Orientation.Horizontal)
        self.splitterGlossary.setChildrenCollapsible(False)
        self.panelGlossaryTree = QWidget(self.splitterGlossary)
        self.panelGlossaryTree.setObjectName(u"panelGlossaryTree")
        self.layoutTree = QVBoxLayout(self.panelGlossaryTree)
        self.layoutTree.setObjectName(u"layoutTree")
        self.layoutTree.setContentsMargins(0, 0, 0, 0)
        self.editGlossarySearch = QLineEdit(self.panelGlossaryTree)
        self.editGlossarySearch.setObjectName(u"editGlossarySearch")
        self.editGlossarySearch.setClearButtonEnabled(True)

        self.layoutTree.addWidget(self.editGlossarySearch)

        self.treeGlossaries = QTreeWidget(self.panelGlossaryTree)
        self.treeGlossaries.setObjectName(u"treeGlossaries")
        self.treeGlossaries.setEditTriggers(QAbstractItemView.EditTrigger.EditKeyPressed)
        self.treeGlossaries.setHeaderHidden(True)

        self.layoutTree.addWidget(self.treeGlossaries)

        self.layoutGlossaryTools = QHBoxLayout()
        self.layoutGlossaryTools.setObjectName(u"layoutGlossaryTools")
        self.buttonAddGlossary = QPushButton(self.panelGlossaryTree)
        self.buttonAddGlossary.setObjectName(u"buttonAddGlossary")

        self.layoutGlossaryTools.addWidget(self.buttonAddGlossary)

        self.buttonDeleteGlossary = QPushButton(self.panelGlossaryTree)
        self.buttonDeleteGlossary.setObjectName(u"buttonDeleteGlossary")

        self.layoutGlossaryTools.addWidget(self.buttonDeleteGlossary)

        self.buttonExportGlossary = QPushButton(self.panelGlossaryTree)
        self.buttonExportGlossary.setObjectName(u"buttonExportGlossary")

        self.layoutGlossaryTools.addWidget(self.buttonExportGlossary)


        self.layoutTree.addLayout(self.layoutGlossaryTools)

        self.splitterGlossary.addWidget(self.panelGlossaryTree)
        self.panelGlossaryTerms = QWidget(self.splitterGlossary)
        self.panelGlossaryTerms.setObjectName(u"panelGlossaryTerms")
        self.layoutTerms = QVBoxLayout(self.panelGlossaryTerms)
        self.layoutTerms.setObjectName(u"layoutTerms")
        self.layoutTerms.setContentsMargins(0, 0, 0, 0)
        self.editGlossaryName = QLineEdit(self.panelGlossaryTerms)
        self.editGlossaryName.setObjectName(u"editGlossaryName")

        self.layoutTerms.addWidget(self.editGlossaryName)

        self.labelGlossaryParent = QLabel(self.panelGlossaryTerms)
        self.labelGlossaryParent.setObjectName(u"labelGlossaryParent")
        self.labelGlossaryParent.setWordWrap(True)

        self.layoutTerms.addWidget(self.labelGlossaryParent)

        self.layoutLanguages = QHBoxLayout()
        self.layoutLanguages.setObjectName(u"layoutLanguages")
        self.labelSource = QLabel(self.panelGlossaryTerms)
        self.labelSource.setObjectName(u"labelSource")

        self.layoutLanguages.addWidget(self.labelSource)

        self.comboGlossarySourceLanguage = QComboBox(self.panelGlossaryTerms)
        self.comboGlossarySourceLanguage.setObjectName(u"comboGlossarySourceLanguage")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.comboGlossarySourceLanguage.sizePolicy().hasHeightForWidth())
        self.comboGlossarySourceLanguage.setSizePolicy(sizePolicy)
        self.comboGlossarySourceLanguage.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)

        self.layoutLanguages.addWidget(self.comboGlossarySourceLanguage)

        self.labelTarget = QLabel(self.panelGlossaryTerms)
        self.labelTarget.setObjectName(u"labelTarget")

        self.layoutLanguages.addWidget(self.labelTarget)

        self.buttonSwapGlossaryLanguages = QPushButton(self.panelGlossaryTerms)
        self.buttonSwapGlossaryLanguages.setObjectName(u"buttonSwapGlossaryLanguages")

        self.layoutLanguages.addWidget(self.buttonSwapGlossaryLanguages)

        self.comboGlossaryTargetLanguage = QComboBox(self.panelGlossaryTerms)
        self.comboGlossaryTargetLanguage.setObjectName(u"comboGlossaryTargetLanguage")
        sizePolicy.setHeightForWidth(self.comboGlossaryTargetLanguage.sizePolicy().hasHeightForWidth())
        self.comboGlossaryTargetLanguage.setSizePolicy(sizePolicy)
        self.comboGlossaryTargetLanguage.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)

        self.layoutLanguages.addWidget(self.comboGlossaryTargetLanguage)


        self.layoutTerms.addLayout(self.layoutLanguages)

        self.dropGlossaryImport = DropZone(self.panelGlossaryTerms)
        self.dropGlossaryImport.setObjectName(u"dropGlossaryImport")

        self.layoutTerms.addWidget(self.dropGlossaryImport)

        self.layoutTermTools = QHBoxLayout()
        self.layoutTermTools.setObjectName(u"layoutTermTools")
        self.editTermSearch = QLineEdit(self.panelGlossaryTerms)
        self.editTermSearch.setObjectName(u"editTermSearch")
        self.editTermSearch.setClearButtonEnabled(True)

        self.layoutTermTools.addWidget(self.editTermSearch)

        self.buttonAddTerm = QPushButton(self.panelGlossaryTerms)
        self.buttonAddTerm.setObjectName(u"buttonAddTerm")

        self.layoutTermTools.addWidget(self.buttonAddTerm)

        self.buttonEditTerm = QPushButton(self.panelGlossaryTerms)
        self.buttonEditTerm.setObjectName(u"buttonEditTerm")

        self.layoutTermTools.addWidget(self.buttonEditTerm)

        self.buttonDeleteTerm = QPushButton(self.panelGlossaryTerms)
        self.buttonDeleteTerm.setObjectName(u"buttonDeleteTerm")

        self.layoutTermTools.addWidget(self.buttonDeleteTerm)


        self.layoutTerms.addLayout(self.layoutTermTools)

        self.labelTermSearchError = QLabel(self.panelGlossaryTerms)
        self.labelTermSearchError.setObjectName(u"labelTermSearchError")
        self.labelTermSearchError.setWordWrap(True)

        self.layoutTerms.addWidget(self.labelTermSearchError)

        self.tableGlossaryTerms = QTableWidget(self.panelGlossaryTerms)
        if (self.tableGlossaryTerms.columnCount() < 6):
            self.tableGlossaryTerms.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableGlossaryTerms.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableGlossaryTerms.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableGlossaryTerms.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableGlossaryTerms.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableGlossaryTerms.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableGlossaryTerms.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tableGlossaryTerms.setObjectName(u"tableGlossaryTerms")
        self.tableGlossaryTerms.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tableGlossaryTerms.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tableGlossaryTerms.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableGlossaryTerms.setWordWrap(True)

        self.layoutTerms.addWidget(self.tableGlossaryTerms)

        self.splitterGlossary.addWidget(self.panelGlossaryTerms)

        self.layoutGlossary.addWidget(self.splitterGlossary)

        self.labelGlossarySaveNotice = QLabel(SettingsGlossaryPage)
        self.labelGlossarySaveNotice.setObjectName(u"labelGlossarySaveNotice")
        self.labelGlossarySaveNotice.setWordWrap(True)

        self.layoutGlossary.addWidget(self.labelGlossarySaveNotice)


        self.retranslateUi(SettingsGlossaryPage)

        QMetaObject.connectSlotsByName(SettingsGlossaryPage)
    # setupUi

    def retranslateUi(self, SettingsGlossaryPage):
        self.labelGame.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u30b2\u30fc\u30e0\uff1a", None))
        self.editGlossarySearch.setPlaceholderText(QCoreApplication.translate("SettingsGlossaryPage", u"\u7528\u8a9e\u96c6\u3092\u691c\u7d22", None))
        ___qtreewidgetitem = self.treeGlossaries.headerItem()
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("SettingsGlossaryPage", u"\u7528\u8a9e\u96c6", None))
        self.buttonAddGlossary.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\uff0b \u7528\u8a9e\u96c6", None))
        self.buttonDeleteGlossary.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u524a\u9664", None))
        self.buttonExportGlossary.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u66f8\u304d\u51fa\u3059\u2026", None))
        self.editGlossaryName.setPlaceholderText(QCoreApplication.translate("SettingsGlossaryPage", u"\u7528\u8a9e\u96c6\u3092\u9078\u629e\u3057\u3066\u304f\u3060\u3055\u3044", None))
        self.labelGlossaryParent.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u89aa\uff1a\u306a\u3057", None))
        self.labelSource.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u539f\u6587\uff1a", None))
        self.labelTarget.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u8a33\uff1a", None))
        self.buttonSwapGlossaryLanguages.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u21c4 \u5165\u308c\u66ff\u3048", None))
        self.editTermSearch.setPlaceholderText(QCoreApplication.translate("SettingsGlossaryPage", u"\u691c\u7d22\uff08\u4f8b\uff1asource:\u9b54\u6cd5 AND NOT memo:\u8981\u78ba\u8a8d\uff09", None))
#if QT_CONFIG(tooltip)
        self.editTermSearch.setToolTip(QCoreApplication.translate("SettingsGlossaryPage", u"source: \u539f\u8a9e / target: \u8a33\u8a9e / variant: \u8868\u8a18\u63fa\u308c / memo: \u30e1\u30e2\n"
"regex:/\u30d1\u30bf\u30fc\u30f3/\u30d5\u30e9\u30b0: \u6b63\u898f\u8868\u73fe\u3002\u901a\u5e38\u691c\u7d22\u306f\u5927\u6587\u5b57\u5c0f\u6587\u5b57\u3092\u533a\u5225\u3057\u307e\u305b\u3093\u3002\n"
"\u6307\u5b9a\u306a\u3057\u306f\u5168\u4f53\u691c\u7d22\u3002AND\u30fbOR\u30fbNOT\u30fb\u5148\u982d\u306e -\u30fb\u62ec\u5f27\u306b\u5bfe\u5fdc\u3002\u7a7a\u767d\u533a\u5207\u308a\u306fAND\u3067\u3059\u3002\n"
"\u512a\u5148\u9806\u4f4d\uff1a\u62ec\u5f27 \u2192 NOT\u30fb- \u2192 AND \u2192 OR\u3002\u6f14\u7b97\u5b50\u306f\u5927\u6587\u5b57\u5c0f\u6587\u5b57\u3092\u533a\u5225\u3057\u307e\u305b\u3093\u3002\n"
"\u7a7a\u767d\u3092\u542b\u3080\u8a9e\u306f\u5f15\u7528\u7b26\u3067\u56f2\u307f\u307e\u3059\u3002\u30d0\u30c3\u30af\u30b9\u30e9\u30c3\u30b7\u30e5\u3067\u7279\u6b8a\u6587\u5b57\u3092\u30a8\u30b9\u30b1\u30fc\u30d7\u3067\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.buttonAddTerm.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\uff0b \u7528\u8a9e", None))
        self.buttonEditTerm.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u7de8\u96c6", None))
        self.buttonDeleteTerm.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u524a\u9664", None))
        self.labelTermSearchError.setText("")
        ___qtablewidgetitem = self.tableGlossaryTerms.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u54c1\u8a5e", None))
        ___qtablewidgetitem1 = self.tableGlossaryTerms.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u539f\u8a9e", None))
        ___qtablewidgetitem2 = self.tableGlossaryTerms.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u6307\u5b9a\u8a33", None))
        ___qtablewidgetitem3 = self.tableGlossaryTerms.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u539f\u6587\u306e\u4ed6\u5f62\u614b", None))
        ___qtablewidgetitem4 = self.tableGlossaryTerms.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u8a33\u306e\u4ed6\u5f62\u614b", None))
        ___qtablewidgetitem5 = self.tableGlossaryTerms.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u30e1\u30e2", None))
        self.labelGlossarySaveNotice.setText(QCoreApplication.translate("SettingsGlossaryPage", u"\u7528\u8a9e\u96c6\u306e\u5909\u66f4\u306f\u5373\u6642\u4fdd\u5b58\u3055\u308c\u307e\u3059\u3002\u8a2d\u5b9a\u753b\u9762\u306e\u30ad\u30e3\u30f3\u30bb\u30eb\u3067\u306f\u5143\u306b\u623b\u308a\u307e\u305b\u3093\u3002", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SettingsGlossaryPage
