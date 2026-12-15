# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'RetranslationDialog.ui'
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
    QPlainTextEdit, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_RetranslationDialog(object):
    def setupUi(self, RetranslationDialog):
        if not RetranslationDialog.objectName():
            RetranslationDialog.setObjectName(u"RetranslationDialog")
        RetranslationDialog.resize(540, 310)
        self.layoutRoot = QVBoxLayout(RetranslationDialog)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.labelTargets = QLabel(RetranslationDialog)
        self.labelTargets.setObjectName(u"labelTargets")
        self.labelTargets.setTextFormat(Qt.PlainText)
        self.labelTargets.setWordWrap(True)

        self.layoutRoot.addWidget(self.labelTargets)

        self.labelInstructions = QLabel(RetranslationDialog)
        self.labelInstructions.setObjectName(u"labelInstructions")

        self.layoutRoot.addWidget(self.labelInstructions)

        self.editInstructions = QPlainTextEdit(RetranslationDialog)
        self.editInstructions.setObjectName(u"editInstructions")
        self.editInstructions.setTabChangesFocus(True)

        self.layoutRoot.addWidget(self.editInstructions)

        self.labelHelp = QLabel(RetranslationDialog)
        self.labelHelp.setObjectName(u"labelHelp")
        self.labelHelp.setWordWrap(True)

        self.layoutRoot.addWidget(self.labelHelp)

        self.labelMultiple = QLabel(RetranslationDialog)
        self.labelMultiple.setObjectName(u"labelMultiple")
        self.labelMultiple.setWordWrap(True)

        self.layoutRoot.addWidget(self.labelMultiple)

        self.layoutButtons = QHBoxLayout()
        self.layoutButtons.setObjectName(u"layoutButtons")
        self.spacerButtons = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutButtons.addItem(self.spacerButtons)

        self.buttonCancel = QPushButton(RetranslationDialog)
        self.buttonCancel.setObjectName(u"buttonCancel")

        self.layoutButtons.addWidget(self.buttonCancel)

        self.buttonUntranslated = QPushButton(RetranslationDialog)
        self.buttonUntranslated.setObjectName(u"buttonUntranslated")

        self.layoutButtons.addWidget(self.buttonUntranslated)

        self.buttonTranslate = QPushButton(RetranslationDialog)
        self.buttonTranslate.setObjectName(u"buttonTranslate")

        self.layoutButtons.addWidget(self.buttonTranslate)


        self.layoutRoot.addLayout(self.layoutButtons)

#if QT_CONFIG(shortcut)
        self.labelInstructions.setBuddy(self.editInstructions)
#endif // QT_CONFIG(shortcut)
        QWidget.setTabOrder(self.editInstructions, self.buttonCancel)
        QWidget.setTabOrder(self.buttonCancel, self.buttonUntranslated)
        QWidget.setTabOrder(self.buttonUntranslated, self.buttonTranslate)

        self.retranslateUi(RetranslationDialog)

        self.buttonTranslate.setDefault(True)


        QMetaObject.connectSlotsByName(RetranslationDialog)
    # setupUi

    def retranslateUi(self, RetranslationDialog):
        RetranslationDialog.setWindowTitle(QCoreApplication.translate("RetranslationDialog", u"\u518d\u7ffb\u8a33", None))
        self.labelTargets.setText(QCoreApplication.translate("RetranslationDialog", u"\u5bfe\u8c61", None))
        self.labelInstructions.setText(QCoreApplication.translate("RetranslationDialog", u"\u8ffd\u52a0\u6307\u793a\uff08\u4efb\u610f\uff09", None))
        self.editInstructions.setPlaceholderText(QCoreApplication.translate("RetranslationDialog", u"\u4f8b\uff1a\u3082\u3063\u3068\u81ea\u7136\u306a\u8868\u73fe\u306b\u3057\u3066\u3001\u656c\u8a9e\u3092\u5916\u3057\u3066\u77ed\u304f", None))
#if QT_CONFIG(accessibility)
        self.editInstructions.setAccessibleName(QCoreApplication.translate("RetranslationDialog", u"\u8ffd\u52a0\u6307\u793a\uff08\u4efb\u610f\uff09", None))
#endif // QT_CONFIG(accessibility)
        self.labelHelp.setText(QCoreApplication.translate("RetranslationDialog", u"\u73fe\u5728\u306e\u8a33\u6587\u3092\u8e0f\u307e\u3048\u3066\u4fee\u6b63\u3057\u307e\u3059\u3002\u7a7a\u6b04\u306e\u5834\u5408\u306f\u901a\u5e38\u306e\u518d\u7ffb\u8a33\u3067\u3059\u3002", None))
        self.labelMultiple.setText(QCoreApplication.translate("RetranslationDialog", u"\u5b9f\u884c\u5bfe\u8c61\u3059\u3079\u3066\u306b\u6307\u793a\u3092\u9069\u7528\u3057\u307e\u3059\u3002", None))
        self.buttonCancel.setText(QCoreApplication.translate("RetranslationDialog", u"\u30ad\u30e3\u30f3\u30bb\u30eb", None))
        self.buttonUntranslated.setText(QCoreApplication.translate("RetranslationDialog", u"\u672a\u7ffb\u8a33\u306e\u307f\u7ffb\u8a33", None))
        self.buttonTranslate.setText(QCoreApplication.translate("RetranslationDialog", u"\u518d\u7ffb\u8a33\u3059\u308b", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_RetranslationDialog
