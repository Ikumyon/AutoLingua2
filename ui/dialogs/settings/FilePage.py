# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FilePage.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QGroupBox, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_SettingsFilePage(object):
    def setupUi(self, SettingsFilePage):
        if not SettingsFilePage.objectName():
            SettingsFilePage.setObjectName(u"SettingsFilePage")
        self.layoutFileSettings = QVBoxLayout(SettingsFilePage)
        self.layoutFileSettings.setObjectName(u"layoutFileSettings")
        self.groupFileSave = QGroupBox(SettingsFilePage)
        self.groupFileSave.setObjectName(u"groupFileSave")
        self.layoutFileSave = QVBoxLayout(self.groupFileSave)
        self.layoutFileSave.setObjectName(u"layoutFileSave")
        self.checkAutoSave = QCheckBox(self.groupFileSave)
        self.checkAutoSave.setObjectName(u"checkAutoSave")

        self.layoutFileSave.addWidget(self.checkAutoSave)

        self.checkBackup = QCheckBox(self.groupFileSave)
        self.checkBackup.setObjectName(u"checkBackup")
        self.checkBackup.setChecked(True)

        self.layoutFileSave.addWidget(self.checkBackup)

        self.checkPreserveEncoding = QCheckBox(self.groupFileSave)
        self.checkPreserveEncoding.setObjectName(u"checkPreserveEncoding")
        self.checkPreserveEncoding.setChecked(True)

        self.layoutFileSave.addWidget(self.checkPreserveEncoding)

        self.checkPreserveLineEndings = QCheckBox(self.groupFileSave)
        self.checkPreserveLineEndings.setObjectName(u"checkPreserveLineEndings")
        self.checkPreserveLineEndings.setChecked(True)

        self.layoutFileSave.addWidget(self.checkPreserveLineEndings)


        self.layoutFileSettings.addWidget(self.groupFileSave)

        self.spacerFileSettingsBottom = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutFileSettings.addItem(self.spacerFileSettingsBottom)


        self.retranslateUi(SettingsFilePage)

        QMetaObject.connectSlotsByName(SettingsFilePage)
    # setupUi

    def retranslateUi(self, SettingsFilePage):
        self.groupFileSave.setTitle(QCoreApplication.translate("SettingsFilePage", u"\u30d5\u30a1\u30a4\u30eb\u4fdd\u5b58", None))
        self.checkAutoSave.setText(QCoreApplication.translate("SettingsFilePage", u"\u81ea\u52d5\u4fdd\u5b58\u3092\u6709\u52b9\u306b\u3059\u308b", None))
        self.checkBackup.setText(QCoreApplication.translate("SettingsFilePage", u"\u4fdd\u5b58\u6642\u306b\u30d0\u30c3\u30af\u30a2\u30c3\u30d7\u3092\u4f5c\u6210", None))
        self.checkPreserveEncoding.setText(QCoreApplication.translate("SettingsFilePage", u"\u5143\u306e\u6587\u5b57\u30b3\u30fc\u30c9\u3092\u4fdd\u6301", None))
        self.checkPreserveLineEndings.setText(QCoreApplication.translate("SettingsFilePage", u"\u5143\u306e\u6539\u884c\u30b3\u30fc\u30c9\u3092\u4fdd\u6301", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SettingsFilePage
