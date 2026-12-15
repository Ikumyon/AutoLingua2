# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ProblemsDialog.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QDialog,
    QHBoxLayout, QHeaderView, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_ProblemsDialog(object):
    def setupUi(self, ProblemsDialog):
        if not ProblemsDialog.objectName():
            ProblemsDialog.setObjectName(u"ProblemsDialog")
        ProblemsDialog.resize(900, 520)
        self.layoutRoot = QVBoxLayout(ProblemsDialog)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.layoutToolbar = QHBoxLayout()
        self.layoutToolbar.setObjectName(u"layoutToolbar")
        self.comboProblemType = QComboBox(ProblemsDialog)
        self.comboProblemType.addItem("")
        self.comboProblemType.addItem("")
        self.comboProblemType.addItem("")
        self.comboProblemType.addItem("")
        self.comboProblemType.setObjectName(u"comboProblemType")

        self.layoutToolbar.addWidget(self.comboProblemType)

        self.editProblemSearch = QLineEdit(ProblemsDialog)
        self.editProblemSearch.setObjectName(u"editProblemSearch")

        self.layoutToolbar.addWidget(self.editProblemSearch)


        self.layoutRoot.addLayout(self.layoutToolbar)

        self.tableProblems = QTableWidget(ProblemsDialog)
        if (self.tableProblems.columnCount() < 4):
            self.tableProblems.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableProblems.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableProblems.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableProblems.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableProblems.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableProblems.setObjectName(u"tableProblems")
        self.tableProblems.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tableProblems.setAlternatingRowColors(True)

        self.layoutRoot.addWidget(self.tableProblems)

        self.layoutBottom = QHBoxLayout()
        self.layoutBottom.setObjectName(u"layoutBottom")
        self.buttonGuideProblems = QPushButton(ProblemsDialog)
        self.buttonGuideProblems.setObjectName(u"buttonGuideProblems")
        self.buttonGuideProblems.setAutoDefault(False)

        self.layoutBottom.addWidget(self.buttonGuideProblems)

        self.buttonGoTo = QPushButton(ProblemsDialog)
        self.buttonGoTo.setObjectName(u"buttonGoTo")

        self.layoutBottom.addWidget(self.buttonGoTo)

        self.spacerBottom = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutBottom.addItem(self.spacerBottom)

        self.buttonClose = QPushButton(ProblemsDialog)
        self.buttonClose.setObjectName(u"buttonClose")

        self.layoutBottom.addWidget(self.buttonClose)


        self.layoutRoot.addLayout(self.layoutBottom)


        self.retranslateUi(ProblemsDialog)

        QMetaObject.connectSlotsByName(ProblemsDialog)
    # setupUi

    def retranslateUi(self, ProblemsDialog):
        ProblemsDialog.setWindowTitle(QCoreApplication.translate("ProblemsDialog", u"\u554f\u984c\u4e00\u89a7", None))
        self.comboProblemType.setItemText(0, QCoreApplication.translate("ProblemsDialog", u"\u3059\u3079\u3066", None))
        self.comboProblemType.setItemText(1, QCoreApplication.translate("ProblemsDialog", u"\u7ffb\u8a33", None))
        self.comboProblemType.setItemText(2, QCoreApplication.translate("ProblemsDialog", u"\u69cb\u6587", None))
        self.comboProblemType.setItemText(3, QCoreApplication.translate("ProblemsDialog", u"\u4fdd\u5b58", None))

        self.editProblemSearch.setPlaceholderText(QCoreApplication.translate("ProblemsDialog", u"\u554f\u984c\u3092\u691c\u7d22", None))
        ___qtablewidgetitem = self.tableProblems.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("ProblemsDialog", u"\u7a2e\u985e", None))
        ___qtablewidgetitem1 = self.tableProblems.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("ProblemsDialog", u"\u5bfe\u8c61", None))
        ___qtablewidgetitem2 = self.tableProblems.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("ProblemsDialog", u"\u5185\u5bb9", None))
        ___qtablewidgetitem3 = self.tableProblems.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("ProblemsDialog", u"\u30d5\u30a1\u30a4\u30eb", None))
        self.buttonGuideProblems.setText(QCoreApplication.translate("ProblemsDialog", u"\u5bfe\u51e6\u65b9\u6cd5", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideProblems.setToolTip(QCoreApplication.translate("ProblemsDialog", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.buttonGoTo.setText(QCoreApplication.translate("ProblemsDialog", u"\u8a72\u5f53\u7b87\u6240\u3078\u79fb\u52d5", None))
        self.buttonClose.setText(QCoreApplication.translate("ProblemsDialog", u"\u9589\u3058\u308b", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_ProblemsDialog
