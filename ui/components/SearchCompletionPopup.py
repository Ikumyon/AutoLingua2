# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SearchCompletionPopup.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QListWidget,
    QListWidgetItem, QSizePolicy, QVBoxLayout, QWidget)

class Ui_SearchCompletionPopupForm(object):
    def setupUi(self, frameSearchCompletion):
        if not frameSearchCompletion.objectName():
            frameSearchCompletion.setObjectName(u"frameSearchCompletion")
        frameSearchCompletion.setFrameShape(QFrame.StyledPanel)
        frameSearchCompletion.setFrameShadow(QFrame.Plain)
        self.layoutSearchCompletion = QVBoxLayout(frameSearchCompletion)
        self.layoutSearchCompletion.setSpacing(0)
        self.layoutSearchCompletion.setObjectName(u"layoutSearchCompletion")
        self.layoutSearchCompletion.setContentsMargins(0, 0, 0, 0)
        self.listCompletions = QListWidget(frameSearchCompletion)
        self.listCompletions.setObjectName(u"listCompletions")
        self.listCompletions.setFrameShape(QFrame.NoFrame)
        self.listCompletions.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.listCompletions.setFocusPolicy(Qt.NoFocus)
        self.listCompletions.setSelectionMode(QAbstractItemView.SingleSelection)

        self.layoutSearchCompletion.addWidget(self.listCompletions)


        self.retranslateUi(frameSearchCompletion)

        QMetaObject.connectSlotsByName(frameSearchCompletion)
    # setupUi

    def retranslateUi(self, frameSearchCompletion):
        pass
    # retranslateUi


from PySide6.QtWidgets import QFrame as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SearchCompletionPopupForm
