# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ParadoxExportSettings.ui'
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

class Ui_ParadoxExportSettings(object):
    def setupUi(self, ParadoxExportSettings):
        if not ParadoxExportSettings.objectName():
            ParadoxExportSettings.setObjectName(u"ParadoxExportSettings")
        self.layoutParadox = QFormLayout(ParadoxExportSettings)
        self.layoutParadox.setObjectName(u"layoutParadox")
        self.layoutParadoxLabel0 = QLabel(ParadoxExportSettings)
        self.layoutParadoxLabel0.setObjectName(u"layoutParadoxLabel0")

        self.layoutParadox.setWidget(0, QFormLayout.ItemRole.LabelRole, self.layoutParadoxLabel0)

        self.comboFolderLayout = QComboBox(ParadoxExportSettings)
        self.comboFolderLayout.addItem("")
        self.comboFolderLayout.addItem("")
        self.comboFolderLayout.setObjectName(u"comboFolderLayout")

        self.layoutParadox.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboFolderLayout)

        self.layoutParadoxLabel1 = QLabel(ParadoxExportSettings)
        self.layoutParadoxLabel1.setObjectName(u"layoutParadoxLabel1")

        self.layoutParadox.setWidget(1, QFormLayout.ItemRole.LabelRole, self.layoutParadoxLabel1)

        self.comboEncoding = QComboBox(ParadoxExportSettings)
        self.comboEncoding.addItem("")
        self.comboEncoding.addItem("")
        self.comboEncoding.setObjectName(u"comboEncoding")

        self.layoutParadox.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboEncoding)


        self.retranslateUi(ParadoxExportSettings)

        QMetaObject.connectSlotsByName(ParadoxExportSettings)
    # setupUi

    def retranslateUi(self, ParadoxExportSettings):
        self.layoutParadoxLabel0.setText(QCoreApplication.translate("ParadoxExportSettings", u"\u30d5\u30a9\u30eb\u30c0\u69cb\u6210\uff1a", None))
        self.comboFolderLayout.setItemText(0, QCoreApplication.translate("ParadoxExportSettings", u"\u8a00\u8a9e\u3054\u3068\u306e\u30d5\u30a9\u30eb\u30c0\u306b\u5206\u3051\u308b", None))
        self.comboFolderLayout.setItemText(1, QCoreApplication.translate("ParadoxExportSettings", u"\u540c\u3058\u30d5\u30a9\u30eb\u30c0\u306b\u914d\u7f6e\u3059\u308b", None))

        self.layoutParadoxLabel1.setText(QCoreApplication.translate("ParadoxExportSettings", u"\u30a8\u30f3\u30b3\u30fc\u30c9\u65b9\u5f0f\uff1a", None))
        self.comboEncoding.setItemText(0, QCoreApplication.translate("ParadoxExportSettings", u"UTF-8 BOM\u4ed8\u304d", None))
        self.comboEncoding.setItemText(1, QCoreApplication.translate("ParadoxExportSettings", u"EU4 CJK\u30a8\u30b9\u30b1\u30fc\u30d7", None))

        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_ParadoxExportSettings
