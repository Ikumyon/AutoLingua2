# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'WorkspaceLanguageDialog.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QDialog, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QTabWidget, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_WorkspaceLanguageDialog(object):
    def setupUi(self, WorkspaceLanguageDialog):
        if not WorkspaceLanguageDialog.objectName():
            WorkspaceLanguageDialog.setObjectName(u"WorkspaceLanguageDialog")
        WorkspaceLanguageDialog.setMinimumSize(QSize(640, 440))
        self.layoutMain = QVBoxLayout(WorkspaceLanguageDialog)
        self.layoutMain.setObjectName(u"layoutMain")
        self.tabs = QTabWidget(WorkspaceLanguageDialog)
        self.tabs.setObjectName(u"tabs")
        self.pageLanguages = QWidget()
        self.pageLanguages.setObjectName(u"pageLanguages")
        self.layoutLanguages = QVBoxLayout(self.pageLanguages)
        self.layoutLanguages.setObjectName(u"layoutLanguages")
        self.editSearch = QLineEdit(self.pageLanguages)
        self.editSearch.setObjectName(u"editSearch")

        self.layoutLanguages.addWidget(self.editSearch)

        self.tableLanguages = QTableWidget(self.pageLanguages)
        if (self.tableLanguages.columnCount() < 3):
            self.tableLanguages.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableLanguages.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableLanguages.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableLanguages.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tableLanguages.setObjectName(u"tableLanguages")
        self.tableLanguages.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tableLanguages.verticalHeader().setVisible(False)

        self.layoutLanguages.addWidget(self.tableLanguages)

        self.tabs.addTab(self.pageLanguages, "")
        self.pageCustom = QWidget()
        self.pageCustom.setObjectName(u"pageCustom")
        self.layoutCustom = QVBoxLayout(self.pageCustom)
        self.layoutCustom.setObjectName(u"layoutCustom")
        self.labelName = QLabel(self.pageCustom)
        self.labelName.setObjectName(u"labelName")

        self.layoutCustom.addWidget(self.labelName)

        self.editName = QLineEdit(self.pageCustom)
        self.editName.setObjectName(u"editName")

        self.layoutCustom.addWidget(self.editName)

        self.labelCode = QLabel(self.pageCustom)
        self.labelCode.setObjectName(u"labelCode")

        self.layoutCustom.addWidget(self.labelCode)

        self.editCode = QLineEdit(self.pageCustom)
        self.editCode.setObjectName(u"editCode")

        self.layoutCustom.addWidget(self.editCode)

        self.labelExplanation = QLabel(self.pageCustom)
        self.labelExplanation.setObjectName(u"labelExplanation")
        self.labelExplanation.setWordWrap(True)

        self.layoutCustom.addWidget(self.labelExplanation)

        self.buttonRegister = QPushButton(self.pageCustom)
        self.buttonRegister.setObjectName(u"buttonRegister")

        self.layoutCustom.addWidget(self.buttonRegister)

        self.spacerCustom = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutCustom.addItem(self.spacerCustom)

        self.tabs.addTab(self.pageCustom, "")

        self.layoutMain.addWidget(self.tabs)

        self.buttonClose = QPushButton(WorkspaceLanguageDialog)
        self.buttonClose.setObjectName(u"buttonClose")

        self.layoutMain.addWidget(self.buttonClose)


        self.retranslateUi(WorkspaceLanguageDialog)

        QMetaObject.connectSlotsByName(WorkspaceLanguageDialog)
    # setupUi

    def retranslateUi(self, WorkspaceLanguageDialog):
        WorkspaceLanguageDialog.setWindowTitle(QCoreApplication.translate("WorkspaceLanguageDialog", u"\u7ffb\u8a33\u5148\u8a00\u8a9e\u3092\u8ffd\u52a0", None))
        self.editSearch.setPlaceholderText(QCoreApplication.translate("WorkspaceLanguageDialog", u"\u540d\u524d\u30fb\u8a00\u8a9e\u30b3\u30fc\u30c9\u3067\u691c\u7d22", None))
        ___qtablewidgetitem = self.tableLanguages.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("WorkspaceLanguageDialog", u"\u8a00\u8a9e", None))
        ___qtablewidgetitem1 = self.tableLanguages.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("WorkspaceLanguageDialog", u"\u30b3\u30fc\u30c9", None))
        ___qtablewidgetitem2 = self.tableLanguages.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("WorkspaceLanguageDialog", u"\u30ef\u30fc\u30af\u30b9\u30da\u30fc\u30b9", None))
        self.tabs.setTabText(self.tabs.indexOf(self.pageLanguages), QCoreApplication.translate("WorkspaceLanguageDialog", u"\u8a00\u8a9e\u4e00\u89a7", None))
        self.labelName.setText(QCoreApplication.translate("WorkspaceLanguageDialog", u"\u8868\u793a\u540d", None))
        self.labelCode.setText(QCoreApplication.translate("WorkspaceLanguageDialog", u"\u8a00\u8a9e\u30b3\u30fc\u30c9", None))
        self.editCode.setPlaceholderText(QCoreApplication.translate("WorkspaceLanguageDialog", u"\u4f8b\uff1apt-BR", None))
        self.labelExplanation.setText(QCoreApplication.translate("WorkspaceLanguageDialog", u"\u8a00\u8a9e\u3092\u672c\u4f53\u306e\u5019\u88dc\u306b\u767b\u9332\u3057\u3001\u3053\u306e\u30d7\u30ed\u30b8\u30a7\u30af\u30c8\u306b\u30ef\u30fc\u30af\u30b9\u30da\u30fc\u30b9\u3092\u8ffd\u52a0\u3057\u307e\u3059\u3002", None))
        self.buttonRegister.setText(QCoreApplication.translate("WorkspaceLanguageDialog", u"\u767b\u9332\u3057\u3066\u8ffd\u52a0", None))
        self.tabs.setTabText(self.tabs.indexOf(self.pageCustom), QCoreApplication.translate("WorkspaceLanguageDialog", u"\u4efb\u610f\u306e\u8a00\u8a9e", None))
        self.buttonClose.setText(QCoreApplication.translate("WorkspaceLanguageDialog", u"\u9589\u3058\u308b", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_WorkspaceLanguageDialog
