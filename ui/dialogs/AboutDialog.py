# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AboutDialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_AboutDialog(object):
    def setupUi(self, AboutDialog):
        if not AboutDialog.objectName():
            AboutDialog.setObjectName(u"AboutDialog")
        AboutDialog.resize(460, 300)
        self.layoutRoot = QVBoxLayout(AboutDialog)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.labelAppName = QLabel(AboutDialog)
        self.labelAppName.setObjectName(u"labelAppName")
        self.labelAppName.setAlignment(Qt.AlignCenter)
        self.labelAppName.setStyleSheet(u"font-size: 24px; font-weight: 700;")

        self.layoutRoot.addWidget(self.labelAppName)

        self.labelDescription = QLabel(AboutDialog)
        self.labelDescription.setObjectName(u"labelDescription")
        self.labelDescription.setAlignment(Qt.AlignCenter)

        self.layoutRoot.addWidget(self.labelDescription)

        self.labelVersion = QLabel(AboutDialog)
        self.labelVersion.setObjectName(u"labelVersion")
        self.labelVersion.setText(u"")
        self.labelVersion.setAlignment(Qt.AlignCenter)

        self.layoutRoot.addWidget(self.labelVersion)

        self.spacerMiddle = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutRoot.addItem(self.spacerMiddle)

        self.buttonClose = QPushButton(AboutDialog)
        self.buttonClose.setObjectName(u"buttonClose")

        self.layoutRoot.addWidget(self.buttonClose)


        self.retranslateUi(AboutDialog)

        QMetaObject.connectSlotsByName(AboutDialog)
    # setupUi

    def retranslateUi(self, AboutDialog):
        AboutDialog.setWindowTitle(QCoreApplication.translate("AboutDialog", u"Autolingua Desktop\u306b\u3064\u3044\u3066", None))
        self.labelAppName.setText(QCoreApplication.translate("AboutDialog", u"Autolingua Desktop", None))
        self.labelDescription.setText(QCoreApplication.translate("AboutDialog", u"Paradox\u30b2\u30fc\u30e0\u5411\u3051\u30ed\u30fc\u30ab\u30e9\u30a4\u30ba\u7ffb\u8a33\u30c4\u30fc\u30eb", None))
        self.buttonClose.setText(QCoreApplication.translate("AboutDialog", u"\u9589\u3058\u308b", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_AboutDialog
