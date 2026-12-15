# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'InputPage.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QLabel,
    QSizePolicy, QWidget)

class Ui_SettingsInputPage(object):
    def setupUi(self, SettingsInputPage):
        if not SettingsInputPage.objectName():
            SettingsInputPage.setObjectName(u"SettingsInputPage")
        self.formInput = QFormLayout(SettingsInputPage)
        self.formInput.setObjectName(u"formInput")
        self.labelVoiceInput = QLabel(SettingsInputPage)
        self.labelVoiceInput.setObjectName(u"labelVoiceInput")

        self.formInput.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelVoiceInput)

        self.comboVoiceInput = QComboBox(SettingsInputPage)
        self.comboVoiceInput.setObjectName(u"comboVoiceInput")

        self.formInput.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboVoiceInput)


        self.retranslateUi(SettingsInputPage)

        QMetaObject.connectSlotsByName(SettingsInputPage)
    # setupUi

    def retranslateUi(self, SettingsInputPage):
        self.labelVoiceInput.setText(QCoreApplication.translate("SettingsInputPage", u"\u97f3\u58f0\u5165\u529b\u65b9\u5f0f", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SettingsInputPage
