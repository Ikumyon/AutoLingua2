# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ThumbnailExportSettings.ui'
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
    QLabel, QPushButton, QSizePolicy, QSpinBox,
    QStackedWidget, QVBoxLayout, QWidget)

class Ui_ThumbnailExportSettings(object):
    def setupUi(self, ThumbnailExportSettings):
        if not ThumbnailExportSettings.objectName():
            ThumbnailExportSettings.setObjectName(u"ThumbnailExportSettings")
        self.layoutThumbnailSettings = QVBoxLayout(ThumbnailExportSettings)
        self.layoutThumbnailSettings.setObjectName(u"layoutThumbnailSettings")
        self.comboImageFormat = QComboBox(ThumbnailExportSettings)
        self.comboImageFormat.addItem("")
        self.comboImageFormat.addItem("")
        self.comboImageFormat.setObjectName(u"comboImageFormat")

        self.layoutThumbnailSettings.addWidget(self.comboImageFormat)

        self.stackImageSettings = QStackedWidget(ThumbnailExportSettings)
        self.stackImageSettings.setObjectName(u"stackImageSettings")
        self.pagePng = QWidget()
        self.pagePng.setObjectName(u"pagePng")
        self.pngForm = QFormLayout(self.pagePng)
        self.pngForm.setObjectName(u"pngForm")
        self.pngFormLabel0 = QLabel(self.pagePng)
        self.pngFormLabel0.setObjectName(u"pngFormLabel0")

        self.pngForm.setWidget(0, QFormLayout.ItemRole.LabelRole, self.pngFormLabel0)

        self.spinCompression = QSpinBox(self.pagePng)
        self.spinCompression.setObjectName(u"spinCompression")
        self.spinCompression.setMinimum(0)
        self.spinCompression.setMaximum(9)
        self.spinCompression.setValue(6)
        self.spinCompression.setEnabled(False)

        self.pngForm.setWidget(0, QFormLayout.ItemRole.FieldRole, self.spinCompression)

        self.checkPngOptimize = QCheckBox(self.pagePng)
        self.checkPngOptimize.setObjectName(u"checkPngOptimize")
        self.checkPngOptimize.setChecked(True)

        self.pngForm.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.checkPngOptimize)

        self.stackImageSettings.addWidget(self.pagePng)
        self.pageJpeg = QWidget()
        self.pageJpeg.setObjectName(u"pageJpeg")
        self.jpegForm = QFormLayout(self.pageJpeg)
        self.jpegForm.setObjectName(u"jpegForm")
        self.jpegFormLabel0 = QLabel(self.pageJpeg)
        self.jpegFormLabel0.setObjectName(u"jpegFormLabel0")

        self.jpegForm.setWidget(0, QFormLayout.ItemRole.LabelRole, self.jpegFormLabel0)

        self.spinQuality = QSpinBox(self.pageJpeg)
        self.spinQuality.setObjectName(u"spinQuality")
        self.spinQuality.setMinimum(1)
        self.spinQuality.setMaximum(100)
        self.spinQuality.setValue(90)

        self.jpegForm.setWidget(0, QFormLayout.ItemRole.FieldRole, self.spinQuality)

        self.jpegFormLabel1 = QLabel(self.pageJpeg)
        self.jpegFormLabel1.setObjectName(u"jpegFormLabel1")

        self.jpegForm.setWidget(1, QFormLayout.ItemRole.LabelRole, self.jpegFormLabel1)

        self.comboSubsampling = QComboBox(self.pageJpeg)
        self.comboSubsampling.addItem("")
        self.comboSubsampling.addItem("")
        self.comboSubsampling.addItem("")
        self.comboSubsampling.setObjectName(u"comboSubsampling")

        self.jpegForm.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboSubsampling)

        self.checkProgressive = QCheckBox(self.pageJpeg)
        self.checkProgressive.setObjectName(u"checkProgressive")
        self.checkProgressive.setChecked(False)

        self.jpegForm.setWidget(2, QFormLayout.ItemRole.SpanningRole, self.checkProgressive)

        self.checkJpegOptimize = QCheckBox(self.pageJpeg)
        self.checkJpegOptimize.setObjectName(u"checkJpegOptimize")
        self.checkJpegOptimize.setChecked(True)

        self.jpegForm.setWidget(3, QFormLayout.ItemRole.SpanningRole, self.checkJpegOptimize)

        self.jpegFormLabel4 = QLabel(self.pageJpeg)
        self.jpegFormLabel4.setObjectName(u"jpegFormLabel4")

        self.jpegForm.setWidget(4, QFormLayout.ItemRole.LabelRole, self.jpegFormLabel4)

        self.buttonBackground = QPushButton(self.pageJpeg)
        self.buttonBackground.setObjectName(u"buttonBackground")

        self.jpegForm.setWidget(4, QFormLayout.ItemRole.FieldRole, self.buttonBackground)

        self.stackImageSettings.addWidget(self.pageJpeg)

        self.layoutThumbnailSettings.addWidget(self.stackImageSettings)

        self.checkMetadata = QCheckBox(ThumbnailExportSettings)
        self.checkMetadata.setObjectName(u"checkMetadata")
        self.checkMetadata.setChecked(True)

        self.layoutThumbnailSettings.addWidget(self.checkMetadata)


        self.retranslateUi(ThumbnailExportSettings)

        self.stackImageSettings.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(ThumbnailExportSettings)
    # setupUi

    def retranslateUi(self, ThumbnailExportSettings):
        self.comboImageFormat.setItemText(0, QCoreApplication.translate("ThumbnailExportSettings", u"PNG", None))
        self.comboImageFormat.setItemText(1, QCoreApplication.translate("ThumbnailExportSettings", u"JPEG", None))

        self.pngFormLabel0.setText(QCoreApplication.translate("ThumbnailExportSettings", u"\u5727\u7e2e\u30ec\u30d9\u30eb", None))
#if QT_CONFIG(tooltip)
        self.spinCompression.setToolTip(QCoreApplication.translate("ThumbnailExportSettings", u"\u5727\u7e2e\u30ec\u30d9\u30eb\n"
"\u753b\u8cea\u306f\u5909\u308f\u308a\u307e\u305b\u3093\u3002PNG\u306e\u6700\u9069\u5316\u304c\u6709\u52b9\u306a\u5834\u5408\u306f\u6700\u9069\u5316\u5074\u3067\u5727\u7e2e\u304c\u6c7a\u307e\u308a\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.checkPngOptimize.setText(QCoreApplication.translate("ThumbnailExportSettings", u"\u5727\u7e2e\u3092\u6700\u9069\u5316", None))
        self.jpegFormLabel0.setText(QCoreApplication.translate("ThumbnailExportSettings", u"\u54c1\u8cea", None))
        self.jpegFormLabel1.setText(QCoreApplication.translate("ThumbnailExportSettings", u"\u8272\u5dee\u30b5\u30d6\u30b5\u30f3\u30d7\u30ea\u30f3\u30b0", None))
        self.comboSubsampling.setItemText(0, QCoreApplication.translate("ThumbnailExportSettings", u"4:4:4", None))
        self.comboSubsampling.setItemText(1, QCoreApplication.translate("ThumbnailExportSettings", u"4:2:2", None))
        self.comboSubsampling.setItemText(2, QCoreApplication.translate("ThumbnailExportSettings", u"4:2:0", None))

#if QT_CONFIG(tooltip)
        self.comboSubsampling.setToolTip(QCoreApplication.translate("ThumbnailExportSettings", u"\u8272\u5dee\u30b5\u30d6\u30b5\u30f3\u30d7\u30ea\u30f3\u30b0\n"
"4:4:4\u306f\u8272\u306e\u7d30\u90e8\u3092\u4fdd\u6301\u30024:2:0\u306f\u5bb9\u91cf\u3092\u6291\u3048\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.checkProgressive.setText(QCoreApplication.translate("ThumbnailExportSettings", u"\u30d7\u30ed\u30b0\u30ec\u30c3\u30b7\u30d6\u4fdd\u5b58", None))
        self.checkJpegOptimize.setText(QCoreApplication.translate("ThumbnailExportSettings", u"\u5727\u7e2e\u3092\u6700\u9069\u5316", None))
        self.jpegFormLabel4.setText(QCoreApplication.translate("ThumbnailExportSettings", u"\u900f\u660e\u90e8\u5206\u306e\u80cc\u666f\u8272", None))
        self.buttonBackground.setText(QCoreApplication.translate("ThumbnailExportSettings", u"#ffffff", None))
        self.checkMetadata.setText(QCoreApplication.translate("ThumbnailExportSettings", u"\u30e1\u30bf\u30c7\u30fc\u30bf\u3092\u4fdd\u6301", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_ThumbnailExportSettings
