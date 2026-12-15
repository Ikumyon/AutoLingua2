# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'DropZone.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_DropZone(object):
    def setupUi(self, DropZone):
        if not DropZone.objectName():
            DropZone.setObjectName(u"DropZone")
        self.layoutRoot = QVBoxLayout(DropZone)
        self.layoutRoot.setSpacing(0)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.layoutRoot.setContentsMargins(0, 0, 0, 0)
        self.frameDropZone = QFrame(DropZone)
        self.frameDropZone.setObjectName(u"frameDropZone")
        self.frameDropZone.setAcceptDrops(True)
        self.frameDropZone.setStyleSheet(u"QFrame#frameDropZone { border-style: dashed; border-width: 1.5px; border-radius: 6px; }")
        self.frameDropZone.setFrameShape(QFrame.Shape.StyledPanel)
        self.layoutDropBody = QVBoxLayout(self.frameDropZone)
        self.layoutDropBody.setSpacing(6)
        self.layoutDropBody.setObjectName(u"layoutDropBody")
        self.layoutDropBody.setContentsMargins(10, 9, 10, 9)
        self.layoutDropContent = QVBoxLayout()
        self.layoutDropContent.setSpacing(0)
        self.layoutDropContent.setObjectName(u"layoutDropContent")

        self.layoutDropBody.addLayout(self.layoutDropContent)

        self.headerDropZone = QWidget(self.frameDropZone)
        self.headerDropZone.setObjectName(u"headerDropZone")
        self.layoutDropInner = QHBoxLayout(self.headerDropZone)
        self.layoutDropInner.setSpacing(8)
        self.layoutDropInner.setObjectName(u"layoutDropInner")
        self.layoutDropInner.setContentsMargins(0, 0, 0, 0)
        self.labelDropIcon = QLabel(self.headerDropZone)
        self.labelDropIcon.setObjectName(u"labelDropIcon")
        self.labelDropIcon.setMaximumSize(QSize(20, 20))
        self.labelDropIcon.setText(u"\U0001f4e4")
        self.labelDropIcon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.layoutDropInner.addWidget(self.labelDropIcon)

        self.labelDropHint = QLabel(self.headerDropZone)
        self.labelDropHint.setObjectName(u"labelDropHint")
        self.labelDropHint.setStyleSheet(u"font-size: 11px;")

        self.layoutDropInner.addWidget(self.labelDropHint)

        self.spacerDropInner = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutDropInner.addItem(self.spacerDropInner)

        self.layoutDropActions = QHBoxLayout()
        self.layoutDropActions.setSpacing(6)
        self.layoutDropActions.setObjectName(u"layoutDropActions")

        self.layoutDropInner.addLayout(self.layoutDropActions)


        self.layoutDropBody.addWidget(self.headerDropZone)


        self.layoutRoot.addWidget(self.frameDropZone)


        self.retranslateUi(DropZone)

        QMetaObject.connectSlotsByName(DropZone)
    # setupUi

    def retranslateUi(self, DropZone):
        self.labelDropHint.setText(QCoreApplication.translate("DropZone", u"\u3053\u3053\u3092\u30af\u30ea\u30c3\u30af\u307e\u305f\u306f\u30d5\u30a1\u30a4\u30eb\u3092\u30c9\u30ed\u30c3\u30d7", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_DropZone
