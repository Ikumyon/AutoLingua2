# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ShortcutPage.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QGroupBox,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QPushButton, QSizePolicy,
    QSpacerItem, QTreeWidget, QTreeWidgetItem, QVBoxLayout,
    QWidget)

class Ui_ShortcutPage(object):
    def setupUi(self, ShortcutPage):
        if not ShortcutPage.objectName():
            ShortcutPage.setObjectName(u"ShortcutPage")
        self.layoutRoot = QVBoxLayout(ShortcutPage)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.layoutRoot.setContentsMargins(0, 0, 0, 0)
        self.layoutSets = QHBoxLayout()
        self.layoutSets.setObjectName(u"layoutSets")
        self.labelSet = QLabel(ShortcutPage)
        self.labelSet.setObjectName(u"labelSet")

        self.layoutSets.addWidget(self.labelSet)

        self.comboSet = QComboBox(ShortcutPage)
        self.comboSet.setObjectName(u"comboSet")

        self.layoutSets.addWidget(self.comboSet)

        self.buttonNewSet = QPushButton(ShortcutPage)
        self.buttonNewSet.setObjectName(u"buttonNewSet")

        self.layoutSets.addWidget(self.buttonNewSet)

        self.buttonDeleteSet = QPushButton(ShortcutPage)
        self.buttonDeleteSet.setObjectName(u"buttonDeleteSet")

        self.layoutSets.addWidget(self.buttonDeleteSet)


        self.layoutRoot.addLayout(self.layoutSets)

        self.editSearch = QLineEdit(ShortcutPage)
        self.editSearch.setObjectName(u"editSearch")
        self.editSearch.setClearButtonEnabled(True)

        self.layoutRoot.addWidget(self.editSearch)

        self.layoutIndex = QHBoxLayout()
        self.layoutIndex.setObjectName(u"layoutIndex")
        self.labelIndex = QLabel(ShortcutPage)
        self.labelIndex.setObjectName(u"labelIndex")

        self.layoutIndex.addWidget(self.labelIndex)

        self.buttonIndexOn = QPushButton(ShortcutPage)
        self.buttonIndexOn.setObjectName(u"buttonIndexOn")
        self.buttonIndexOn.setCheckable(True)
        self.buttonIndexOn.setAutoExclusive(True)

        self.layoutIndex.addWidget(self.buttonIndexOn)

        self.buttonIndexOff = QPushButton(ShortcutPage)
        self.buttonIndexOff.setObjectName(u"buttonIndexOff")
        self.buttonIndexOff.setCheckable(True)
        self.buttonIndexOff.setAutoExclusive(True)

        self.layoutIndex.addWidget(self.buttonIndexOff)

        self.spacerIndex = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutIndex.addItem(self.spacerIndex)


        self.layoutRoot.addLayout(self.layoutIndex)

        self.labelErrors = QLabel(ShortcutPage)
        self.labelErrors.setObjectName(u"labelErrors")
        self.labelErrors.setWordWrap(True)
        self.labelErrors.setTextFormat(Qt.PlainText)

        self.layoutRoot.addWidget(self.labelErrors)

        self.treeShortcuts = QTreeWidget(ShortcutPage)
        self.treeShortcuts.setObjectName(u"treeShortcuts")
        self.treeShortcuts.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.treeShortcuts.setSelectionMode(QAbstractItemView.SingleSelection)

        self.layoutRoot.addWidget(self.treeShortcuts)

        self.labelSelected = QLabel(ShortcutPage)
        self.labelSelected.setObjectName(u"labelSelected")
        self.labelSelected.setTextFormat(Qt.PlainText)

        self.layoutRoot.addWidget(self.labelSelected)

        self.labelLocation = QLabel(ShortcutPage)
        self.labelLocation.setObjectName(u"labelLocation")
        self.labelLocation.setTextFormat(Qt.PlainText)

        self.layoutRoot.addWidget(self.labelLocation)

        self.layoutBindings = QHBoxLayout()
        self.layoutBindings.setObjectName(u"layoutBindings")
        self.listKeys = QListWidget(ShortcutPage)
        self.listKeys.setObjectName(u"listKeys")
        self.listKeys.setMaximumHeight(90)

        self.layoutBindings.addWidget(self.listKeys)

        self.layoutKeyButtons = QVBoxLayout()
        self.layoutKeyButtons.setObjectName(u"layoutKeyButtons")
        self.buttonAddKey = QPushButton(ShortcutPage)
        self.buttonAddKey.setObjectName(u"buttonAddKey")

        self.layoutKeyButtons.addWidget(self.buttonAddKey)

        self.buttonChangeKey = QPushButton(ShortcutPage)
        self.buttonChangeKey.setObjectName(u"buttonChangeKey")

        self.layoutKeyButtons.addWidget(self.buttonChangeKey)

        self.buttonRemoveKey = QPushButton(ShortcutPage)
        self.buttonRemoveKey.setObjectName(u"buttonRemoveKey")

        self.layoutKeyButtons.addWidget(self.buttonRemoveKey)


        self.layoutBindings.addLayout(self.layoutKeyButtons)


        self.layoutRoot.addLayout(self.layoutBindings)

        self.groupConflict = QGroupBox(ShortcutPage)
        self.groupConflict.setObjectName(u"groupConflict")
        self.layoutConflict = QVBoxLayout(self.groupConflict)
        self.layoutConflict.setObjectName(u"layoutConflict")
        self.labelConflict = QLabel(self.groupConflict)
        self.labelConflict.setObjectName(u"labelConflict")
        self.labelConflict.setWordWrap(True)
        self.labelConflict.setTextFormat(Qt.PlainText)

        self.layoutConflict.addWidget(self.labelConflict)

        self.layoutConflictButtons = QHBoxLayout()
        self.layoutConflictButtons.setObjectName(u"layoutConflictButtons")
        self.buttonGoConflict = QPushButton(self.groupConflict)
        self.buttonGoConflict.setObjectName(u"buttonGoConflict")

        self.layoutConflictButtons.addWidget(self.buttonGoConflict)

        self.buttonReplace = QPushButton(self.groupConflict)
        self.buttonReplace.setObjectName(u"buttonReplace")

        self.layoutConflictButtons.addWidget(self.buttonReplace)


        self.layoutConflict.addLayout(self.layoutConflictButtons)


        self.layoutRoot.addWidget(self.groupConflict)

        self.layoutRestore = QHBoxLayout()
        self.layoutRestore.setObjectName(u"layoutRestore")
        self.buttonUndo = QPushButton(ShortcutPage)
        self.buttonUndo.setObjectName(u"buttonUndo")

        self.layoutRestore.addWidget(self.buttonUndo)

        self.buttonClear = QPushButton(ShortcutPage)
        self.buttonClear.setObjectName(u"buttonClear")

        self.layoutRestore.addWidget(self.buttonClear)

        self.buttonReset = QPushButton(ShortcutPage)
        self.buttonReset.setObjectName(u"buttonReset")

        self.layoutRestore.addWidget(self.buttonReset)


        self.layoutRoot.addLayout(self.layoutRestore)


        self.retranslateUi(ShortcutPage)

        QMetaObject.connectSlotsByName(ShortcutPage)
    # setupUi

    def retranslateUi(self, ShortcutPage):
        self.labelSet.setText(QCoreApplication.translate("ShortcutPage", u"\u30bb\u30c3\u30c8\uff1a", None))
        self.buttonNewSet.setText(QCoreApplication.translate("ShortcutPage", u"\u65b0\u898f\u30bb\u30c3\u30c8", None))
        self.buttonDeleteSet.setText(QCoreApplication.translate("ShortcutPage", u"\u30bb\u30c3\u30c8\u524a\u9664", None))
        self.editSearch.setPlaceholderText(QCoreApplication.translate("ShortcutPage", u"\u64cd\u4f5c\u540d\u30fb\u5834\u6240\u30fb\u30ad\u30fc\u30fb\u6709\u52b9\u7bc4\u56f2\u3067\u691c\u7d22...", None))
        self.labelIndex.setText(QCoreApplication.translate("ShortcutPage", u"\u7d22\u5f15\u6a5f\u80fd\uff08\u30c4\u30fc\u30eb\u30c1\u30c3\u30d7\uff09\uff1a", None))
        self.buttonIndexOn.setText(QCoreApplication.translate("ShortcutPage", u"ON", None))
        self.buttonIndexOff.setText(QCoreApplication.translate("ShortcutPage", u"OFF", None))
        self.labelErrors.setText("")
        ___qtreewidgetitem = self.treeShortcuts.headerItem()
        ___qtreewidgetitem.setText(2, QCoreApplication.translate("ShortcutPage", u"\u6709\u52b9\u7bc4\u56f2", None))
        ___qtreewidgetitem.setText(1, QCoreApplication.translate("ShortcutPage", u"\u30b7\u30e7\u30fc\u30c8\u30ab\u30c3\u30c8", None))
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("ShortcutPage", u"\u30b3\u30de\u30f3\u30c9", None))
        self.labelSelected.setText(QCoreApplication.translate("ShortcutPage", u"\u9078\u629e\u4e2d\u306e\u30b3\u30de\u30f3\u30c9\uff1a\u306a\u3057", None))
        self.labelLocation.setText(QCoreApplication.translate("ShortcutPage", u"\u5834\u6240\uff1a", None))
        self.buttonAddKey.setText(QCoreApplication.translate("ShortcutPage", u"\u30ad\u30fc\u3092\u8ffd\u52a0", None))
        self.buttonChangeKey.setText(QCoreApplication.translate("ShortcutPage", u"\u5909\u66f4", None))
        self.buttonRemoveKey.setText(QCoreApplication.translate("ShortcutPage", u"\u524a\u9664", None))
        self.groupConflict.setTitle(QCoreApplication.translate("ShortcutPage", u"\u7af6\u5408\u30b7\u30e7\u30fc\u30c8\u30ab\u30c3\u30c8", None))
        self.labelConflict.setText("")
        self.buttonGoConflict.setText(QCoreApplication.translate("ShortcutPage", u"\u7af6\u5408\u5148\u306b\u79fb\u52d5", None))
        self.buttonReplace.setText(QCoreApplication.translate("ShortcutPage", u"\u7f6e\u304d\u63db\u3048\u308b", None))
        self.buttonUndo.setText(QCoreApplication.translate("ShortcutPage", u"\u53d6\u308a\u6d88\u3057", None))
        self.buttonClear.setText(QCoreApplication.translate("ShortcutPage", u"\u6d88\u53bb", None))
        self.buttonReset.setText(QCoreApplication.translate("ShortcutPage", u"\u65e2\u5b9a\u306b\u623b\u3059", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_ShortcutPage
