# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GlossaryImportDialog.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialog,
    QDialogButtonBox, QHBoxLayout, QLabel, QPushButton,
    QRadioButton, QSizePolicy, QVBoxLayout, QWidget)

class Ui_GlossaryImportDialog(object):
    def setupUi(self, GlossaryImportDialog):
        if not GlossaryImportDialog.objectName():
            GlossaryImportDialog.setObjectName(u"GlossaryImportDialog")
        self.layoutImport = QVBoxLayout(GlossaryImportDialog)
        self.layoutImport.setObjectName(u"layoutImport")
        self.buttonGuideImport = QPushButton(GlossaryImportDialog)
        self.buttonGuideImport.setObjectName(u"buttonGuideImport")
        self.buttonGuideImport.setAutoDefault(False)

        self.layoutImport.addWidget(self.buttonGuideImport)

        self.layoutFormat = QHBoxLayout()
        self.layoutFormat.setObjectName(u"layoutFormat")
        self.labelFormat = QLabel(GlossaryImportDialog)
        self.labelFormat.setObjectName(u"labelFormat")

        self.layoutFormat.addWidget(self.labelFormat)

        self.comboImportFormat = QComboBox(GlossaryImportDialog)
        self.comboImportFormat.setObjectName(u"comboImportFormat")

        self.layoutFormat.addWidget(self.comboImportFormat)


        self.layoutImport.addLayout(self.layoutFormat)

        self.layoutDirection = QHBoxLayout()
        self.layoutDirection.setObjectName(u"layoutDirection")
        self.labelImportDirection = QLabel(GlossaryImportDialog)
        self.labelImportDirection.setObjectName(u"labelImportDirection")

        self.layoutDirection.addWidget(self.labelImportDirection)

        self.buttonSwapImport = QPushButton(GlossaryImportDialog)
        self.buttonSwapImport.setObjectName(u"buttonSwapImport")

        self.layoutDirection.addWidget(self.buttonSwapImport)


        self.layoutImport.addLayout(self.layoutDirection)

        self.labelDetails = QLabel(GlossaryImportDialog)
        self.labelDetails.setObjectName(u"labelDetails")
        self.labelDetails.setTextFormat(Qt.TextFormat.PlainText)
        self.labelDetails.setWordWrap(True)

        self.layoutImport.addWidget(self.labelDetails)

        self.radioMerge = QRadioButton(GlossaryImportDialog)
        self.radioMerge.setObjectName(u"radioMerge")
        self.radioMerge.setChecked(True)

        self.layoutImport.addWidget(self.radioMerge)

        self.radioNew = QRadioButton(GlossaryImportDialog)
        self.radioNew.setObjectName(u"radioNew")

        self.layoutImport.addWidget(self.radioNew)

        self.labelExplanation = QLabel(GlossaryImportDialog)
        self.labelExplanation.setObjectName(u"labelExplanation")
        self.labelExplanation.setWordWrap(True)

        self.layoutImport.addWidget(self.labelExplanation)

        self.buttonBox = QDialogButtonBox(GlossaryImportDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)

        self.layoutImport.addWidget(self.buttonBox)


        self.retranslateUi(GlossaryImportDialog)

        QMetaObject.connectSlotsByName(GlossaryImportDialog)
    # setupUi

    def retranslateUi(self, GlossaryImportDialog):
        GlossaryImportDialog.setWindowTitle(QCoreApplication.translate("GlossaryImportDialog", u"\u7528\u8a9e\u96c6\u3092\u53d6\u308a\u8fbc\u3080", None))
        self.buttonGuideImport.setText(QCoreApplication.translate("GlossaryImportDialog", u"\u53d6\u308a\u8fbc\u307f\u306e\u30ac\u30a4\u30c9", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideImport.setToolTip(QCoreApplication.translate("GlossaryImportDialog", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.labelFormat.setText(QCoreApplication.translate("GlossaryImportDialog", u"\u5f62\u5f0f\uff1a", None))
        self.labelImportDirection.setText("")
        self.buttonSwapImport.setText(QCoreApplication.translate("GlossaryImportDialog", u"\u21c4 \u5165\u308c\u66ff\u3048", None))
        self.labelDetails.setText("")
        self.radioMerge.setText(QCoreApplication.translate("GlossaryImportDialog", u"\u9078\u629e\u3057\u305f\u7528\u8a9e\u96c6\u3078\u7d71\u5408", None))
        self.radioNew.setText(QCoreApplication.translate("GlossaryImportDialog", u"\u9078\u629e\u3057\u305f\u7528\u8a9e\u96c6\u306e\u914d\u4e0b\u306b\u65b0\u898f\u4f5c\u6210", None))
        self.labelExplanation.setText("")
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_GlossaryImportDialog
