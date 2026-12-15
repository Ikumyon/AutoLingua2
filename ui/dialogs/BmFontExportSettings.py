# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'BmFontExportSettings.ui'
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

class Ui_BmFontExportSettings(object):
    def setupUi(self, BmFontExportSettings):
        if not BmFontExportSettings.objectName():
            BmFontExportSettings.setObjectName(u"BmFontExportSettings")
        self.layoutBmFont = QFormLayout(BmFontExportSettings)
        self.layoutBmFont.setObjectName(u"layoutBmFont")
        self.layoutBmFontLabel0 = QLabel(BmFontExportSettings)
        self.layoutBmFontLabel0.setObjectName(u"layoutBmFontLabel0")

        self.layoutBmFont.setWidget(0, QFormLayout.ItemRole.LabelRole, self.layoutBmFontLabel0)

        self.comboTarget = QComboBox(BmFontExportSettings)
        self.comboTarget.addItem("")
        self.comboTarget.addItem("")
        self.comboTarget.setObjectName(u"comboTarget")

        self.layoutBmFont.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboTarget)


        self.retranslateUi(BmFontExportSettings)

        QMetaObject.connectSlotsByName(BmFontExportSettings)
    # setupUi

    def retranslateUi(self, BmFontExportSettings):
        self.layoutBmFontLabel0.setText(QCoreApplication.translate("BmFontExportSettings", u"\u5bfe\u8c61\u30c6\u30ad\u30b9\u30c8\uff1a", None))
        self.comboTarget.setItemText(0, QCoreApplication.translate("BmFontExportSettings", u"\u8a33\u6587\uff08\u7ffb\u8a33\uff09", None))
        self.comboTarget.setItemText(1, QCoreApplication.translate("BmFontExportSettings", u"\u539f\u6587", None))

        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_BmFontExportSettings
