# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AutomationTriggerConfirm.ui'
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
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_AutomationTriggerConfirm(object):
    def setupUi(self, AutomationTriggerConfirm):
        if not AutomationTriggerConfirm.objectName():
            AutomationTriggerConfirm.setObjectName(u"AutomationTriggerConfirm")
        AutomationTriggerConfirm.setMinimumSize(QSize(440, 0))
        self.layoutMain = QVBoxLayout(AutomationTriggerConfirm)
        self.layoutMain.setObjectName(u"layoutMain")
        self.labelConfirm = QLabel(AutomationTriggerConfirm)
        self.labelConfirm.setObjectName(u"labelConfirm")
        self.labelConfirm.setTextFormat(Qt.PlainText)
        self.labelConfirm.setWordWrap(True)

        self.layoutMain.addWidget(self.labelConfirm)

        self.labelDetails = QLabel(AutomationTriggerConfirm)
        self.labelDetails.setObjectName(u"labelDetails")
        self.labelDetails.setTextFormat(Qt.PlainText)
        self.labelDetails.setWordWrap(True)
        self.labelDetails.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.layoutMain.addWidget(self.labelDetails)

        self.layoutButtons = QHBoxLayout()
        self.layoutButtons.setObjectName(u"layoutButtons")
        self.spacerButtons = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutButtons.addItem(self.spacerButtons)

        self.buttonCancel = QPushButton(AutomationTriggerConfirm)
        self.buttonCancel.setObjectName(u"buttonCancel")
        self.buttonCancel.setAutoDefault(False)

        self.layoutButtons.addWidget(self.buttonCancel)

        self.buttonExecute = QPushButton(AutomationTriggerConfirm)
        self.buttonExecute.setObjectName(u"buttonExecute")
        self.buttonExecute.setAutoDefault(False)

        self.layoutButtons.addWidget(self.buttonExecute)


        self.layoutMain.addLayout(self.layoutButtons)


        self.retranslateUi(AutomationTriggerConfirm)

        self.buttonCancel.setDefault(True)


        QMetaObject.connectSlotsByName(AutomationTriggerConfirm)
    # setupUi

    def retranslateUi(self, AutomationTriggerConfirm):
        AutomationTriggerConfirm.setWindowTitle(QCoreApplication.translate("AutomationTriggerConfirm", u"\u81ea\u52d5\u5316\u30b9\u30af\u30ea\u30d7\u30c8\u306e\u5b9f\u884c\u78ba\u8a8d", None))
        self.labelConfirm.setText("")
        self.labelDetails.setText("")
        self.buttonCancel.setText(QCoreApplication.translate("AutomationTriggerConfirm", u"\u30ad\u30e3\u30f3\u30bb\u30eb", None))
        self.buttonExecute.setText(QCoreApplication.translate("AutomationTriggerConfirm", u"\u5b9f\u884c", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_AutomationTriggerConfirm
