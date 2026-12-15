# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'LanguagePage.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFormLayout,
    QLabel, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_SetupLanguagePage(object):
    def setupUi(self, SetupLanguagePage):
        if not SetupLanguagePage.objectName():
            SetupLanguagePage.setObjectName(u"SetupLanguagePage")
        SetupLanguagePage.setMinimumSize(QSize(580, 340))
        self.layoutLanguage = QVBoxLayout(SetupLanguagePage)
        self.layoutLanguage.setObjectName(u"layoutLanguage")
        self.labelTitle = QLabel(SetupLanguagePage)
        self.labelTitle.setObjectName(u"labelTitle")
        self.labelTitle.setWordWrap(True)

        self.layoutLanguage.addWidget(self.labelTitle)

        self.formLanguage = QFormLayout()
        self.formLanguage.setObjectName(u"formLanguage")
        self.labelLanguage = QLabel(SetupLanguagePage)
        self.labelLanguage.setObjectName(u"labelLanguage")

        self.formLanguage.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelLanguage)

        self.comboLanguage = QComboBox(SetupLanguagePage)
        self.comboLanguage.setObjectName(u"comboLanguage")

        self.formLanguage.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboLanguage)


        self.layoutLanguage.addLayout(self.formLanguage)

        self.checkSelfTranslation = QCheckBox(SetupLanguagePage)
        self.checkSelfTranslation.setObjectName(u"checkSelfTranslation")

        self.layoutLanguage.addWidget(self.checkSelfTranslation)

        self.languageSpacer = QSpacerItem(20, 180, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutLanguage.addItem(self.languageSpacer)


        self.retranslateUi(SetupLanguagePage)

        QMetaObject.connectSlotsByName(SetupLanguagePage)
    # setupUi

    def retranslateUi(self, SetupLanguagePage):
#if QT_CONFIG(accessibility)
        SetupLanguagePage.setAccessibleName(QCoreApplication.translate("SetupLanguagePage", u"\u8a00\u8a9e\u3092\u9078\u3076", None))
#endif // QT_CONFIG(accessibility)
        self.labelTitle.setText(QCoreApplication.translate("SetupLanguagePage", u"\u8868\u793a\u306b\u4f7f\u7528\u3059\u308b\u8a00\u8a9e\u3092\u9078\u3093\u3067\u304f\u3060\u3055\u3044", None))
        self.labelLanguage.setText(QCoreApplication.translate("SetupLanguagePage", u"\u8868\u793a\u8a00\u8a9e", None))
        self.comboLanguage.setPlaceholderText(QCoreApplication.translate("SetupLanguagePage", u"\u8a00\u8a9e\u3092\u9078\u629e\u3057\u3066\u304f\u3060\u3055\u3044", None))
        self.checkSelfTranslation.setText(QCoreApplication.translate("SetupLanguagePage", u"\u81ea\u8eab\u306e\u7ffb\u8a33\u3067\u65b0\u3057\u3044\u8a00\u8a9e\u3092\u4f5c\u308b", None))
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SetupLanguagePage
