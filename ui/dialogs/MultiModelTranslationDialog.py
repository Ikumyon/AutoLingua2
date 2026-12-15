# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MultiModelTranslationDialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QGroupBox, QHBoxLayout,
    QLabel, QPlainTextEdit, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_MultiModelTranslationDialog(object):
    def setupUi(self, MultiModelTranslationDialog):
        if not MultiModelTranslationDialog.objectName():
            MultiModelTranslationDialog.setObjectName(u"MultiModelTranslationDialog")
        MultiModelTranslationDialog.resize(720, 560)
        self.layoutMain = QVBoxLayout(MultiModelTranslationDialog)
        self.layoutMain.setObjectName(u"layoutMain")
        self.groupSource = QGroupBox(MultiModelTranslationDialog)
        self.groupSource.setObjectName(u"groupSource")
        self.layoutSource = QVBoxLayout(self.groupSource)
        self.layoutSource.setObjectName(u"layoutSource")
        self.editSource = QPlainTextEdit(self.groupSource)
        self.editSource.setObjectName(u"editSource")
        self.editSource.setMaximumHeight(90)
        self.editSource.setReadOnly(True)

        self.layoutSource.addWidget(self.editSource)


        self.layoutMain.addWidget(self.groupSource)

        self.labelResultsTitle = QLabel(MultiModelTranslationDialog)
        self.labelResultsTitle.setObjectName(u"labelResultsTitle")
        self.labelResultsTitle.setStyleSheet(u"font-weight: 600; margin-top: 4px;")

        self.layoutMain.addWidget(self.labelResultsTitle)

        self.scrollAreaResults = QScrollArea(MultiModelTranslationDialog)
        self.scrollAreaResults.setObjectName(u"scrollAreaResults")
        self.scrollAreaResults.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 698, 340))
        self.layoutResultsList = QVBoxLayout(self.scrollAreaWidgetContents)
        self.layoutResultsList.setSpacing(8)
        self.layoutResultsList.setObjectName(u"layoutResultsList")
        self.layoutResultsList.setContentsMargins(4, 4, 4, 4)
        self.scrollAreaResults.setWidget(self.scrollAreaWidgetContents)

        self.layoutMain.addWidget(self.scrollAreaResults)

        self.layoutBottom = QHBoxLayout()
        self.layoutBottom.setObjectName(u"layoutBottom")
        self.spacerBottom = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutBottom.addItem(self.spacerBottom)

        self.buttonClose = QPushButton(MultiModelTranslationDialog)
        self.buttonClose.setObjectName(u"buttonClose")

        self.layoutBottom.addWidget(self.buttonClose)


        self.layoutMain.addLayout(self.layoutBottom)


        self.retranslateUi(MultiModelTranslationDialog)

        QMetaObject.connectSlotsByName(MultiModelTranslationDialog)
    # setupUi

    def retranslateUi(self, MultiModelTranslationDialog):
        MultiModelTranslationDialog.setWindowTitle(QCoreApplication.translate("MultiModelTranslationDialog", u"\u5168\u30e2\u30c7\u30eb\u7ffb\u8a33\u7d50\u679c", None))
        self.groupSource.setTitle(QCoreApplication.translate("MultiModelTranslationDialog", u"\u539f\u6587", None))
        self.labelResultsTitle.setText(QCoreApplication.translate("MultiModelTranslationDialog", u"\u767b\u9332\u30e2\u30c7\u30eb\u3054\u3068\u306e\u7ffb\u8a33\u7d50\u679c:", None))
        self.buttonClose.setText(QCoreApplication.translate("MultiModelTranslationDialog", u"\u9589\u3058\u308b", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_MultiModelTranslationDialog
