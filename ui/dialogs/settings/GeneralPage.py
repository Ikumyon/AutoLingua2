# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GeneralPage.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QFrame,
    QLabel, QSizePolicy, QVBoxLayout, QWidget)

class Ui_SettingsGeneralPage(object):
    def setupUi(self, SettingsGeneralPage):
        if not SettingsGeneralPage.objectName():
            SettingsGeneralPage.setObjectName(u"SettingsGeneralPage")
        SettingsGeneralPage.resize(680, 550)
        self.formGeneral = QFormLayout(SettingsGeneralPage)
        self.formGeneral.setObjectName(u"formGeneral")
        self.translationSeparator = QFrame(SettingsGeneralPage)
        self.translationSeparator.setObjectName(u"translationSeparator")
        self.translationSeparator.setFrameShape(QFrame.HLine)

        self.formGeneral.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.translationSeparator)

        self.selfTranslationContainer = QWidget(SettingsGeneralPage)
        self.selfTranslationContainer.setObjectName(u"selfTranslationContainer")
        self.layoutSelfTranslationContainer = QVBoxLayout(self.selfTranslationContainer)
        self.layoutSelfTranslationContainer.setObjectName(u"layoutSelfTranslationContainer")
        self.layoutSelfTranslationContainer.setContentsMargins(0, 0, 0, 0)

        self.formGeneral.setWidget(2, QFormLayout.ItemRole.SpanningRole, self.selfTranslationContainer)

        self.labelUiLanguage = QLabel(SettingsGeneralPage)
        self.labelUiLanguage.setObjectName(u"labelUiLanguage")

        self.formGeneral.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelUiLanguage)

        self.comboUiLanguage = QComboBox(SettingsGeneralPage)
        self.comboUiLanguage.addItem("")
        self.comboUiLanguage.setObjectName(u"comboUiLanguage")

        self.formGeneral.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboUiLanguage)


        self.retranslateUi(SettingsGeneralPage)

        QMetaObject.connectSlotsByName(SettingsGeneralPage)
    # setupUi

    def retranslateUi(self, SettingsGeneralPage):
        self.labelUiLanguage.setText(QCoreApplication.translate("SettingsGeneralPage", u"UI\u8a00\u8a9e", None))
        self.comboUiLanguage.setItemText(0, QCoreApplication.translate("SettingsGeneralPage", u"\u65e5\u672c\u8a9e", None))

        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SettingsGeneralPage
