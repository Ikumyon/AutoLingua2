# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'TranslationPage.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHBoxLayout,
    QLabel, QSizePolicy, QSlider, QSpinBox,
    QVBoxLayout, QWidget)

class Ui_SettingsTranslationPage(object):
    def setupUi(self, SettingsTranslationPage):
        if not SettingsTranslationPage.objectName():
            SettingsTranslationPage.setObjectName(u"SettingsTranslationPage")
        self.formTranslation = QFormLayout(SettingsTranslationPage)
        self.formTranslation.setObjectName(u"formTranslation")
        self.labelHighModel = QLabel(SettingsTranslationPage)
        self.labelHighModel.setObjectName(u"labelHighModel")

        self.formTranslation.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelHighModel)

        self.layoutHighModel = QHBoxLayout()
        self.layoutHighModel.setSpacing(6)
        self.layoutHighModel.setObjectName(u"layoutHighModel")
        self.comboHighModel = QComboBox(SettingsTranslationPage)
        self.comboHighModel.setObjectName(u"comboHighModel")

        self.layoutHighModel.addWidget(self.comboHighModel)

        self.labelHighThinking = QLabel(SettingsTranslationPage)
        self.labelHighThinking.setObjectName(u"labelHighThinking")

        self.layoutHighModel.addWidget(self.labelHighThinking)

        self.comboHighThinking = QComboBox(SettingsTranslationPage)
        self.comboHighThinking.setObjectName(u"comboHighThinking")

        self.layoutHighModel.addWidget(self.comboHighThinking)

        self.layoutHighModel.setStretch(0, 1)

        self.formTranslation.setLayout(0, QFormLayout.ItemRole.FieldRole, self.layoutHighModel)

        self.labelLowModel = QLabel(SettingsTranslationPage)
        self.labelLowModel.setObjectName(u"labelLowModel")

        self.formTranslation.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelLowModel)

        self.layoutLowModel = QHBoxLayout()
        self.layoutLowModel.setSpacing(6)
        self.layoutLowModel.setObjectName(u"layoutLowModel")
        self.comboLowModel = QComboBox(SettingsTranslationPage)
        self.comboLowModel.setObjectName(u"comboLowModel")

        self.layoutLowModel.addWidget(self.comboLowModel)

        self.labelLowThinking = QLabel(SettingsTranslationPage)
        self.labelLowThinking.setObjectName(u"labelLowThinking")

        self.layoutLowModel.addWidget(self.labelLowThinking)

        self.comboLowThinking = QComboBox(SettingsTranslationPage)
        self.comboLowThinking.setObjectName(u"comboLowThinking")

        self.layoutLowModel.addWidget(self.comboLowThinking)

        self.layoutLowModel.setStretch(0, 1)

        self.formTranslation.setLayout(1, QFormLayout.ItemRole.FieldRole, self.layoutLowModel)

        self.labelLowModelRange = QLabel(SettingsTranslationPage)
        self.labelLowModelRange.setObjectName(u"labelLowModelRange")

        self.formTranslation.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelLowModelRange)

        self.widgetLowModelRange = QWidget(SettingsTranslationPage)
        self.widgetLowModelRange.setObjectName(u"widgetLowModelRange")
        self.layoutLowModelRange = QVBoxLayout(self.widgetLowModelRange)
        self.layoutLowModelRange.setObjectName(u"layoutLowModelRange")
        self.layoutLowModelRange.setContentsMargins(0, 0, 0, 0)
        self.sliderLowModelRange = QSlider(self.widgetLowModelRange)
        self.sliderLowModelRange.setObjectName(u"sliderLowModelRange")
        self.sliderLowModelRange.setMaximum(2)
        self.sliderLowModelRange.setValue(1)
        self.sliderLowModelRange.setOrientation(Qt.Horizontal)
        self.sliderLowModelRange.setTickPosition(QSlider.TicksBelow)
        self.sliderLowModelRange.setTickInterval(1)

        self.layoutLowModelRange.addWidget(self.sliderLowModelRange)

        self.layoutLowModelPositions = QHBoxLayout()
        self.layoutLowModelPositions.setSpacing(0)
        self.layoutLowModelPositions.setObjectName(u"layoutLowModelPositions")
        self.layoutLowModelPositions.setContentsMargins(0, 0, 0, 0)
        self.labelLowModelPositionNarrow = QLabel(self.widgetLowModelRange)
        self.labelLowModelPositionNarrow.setObjectName(u"labelLowModelPositionNarrow")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.labelLowModelPositionNarrow.sizePolicy().hasHeightForWidth())
        self.labelLowModelPositionNarrow.setSizePolicy(sizePolicy)
        self.labelLowModelPositionNarrow.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)

        self.layoutLowModelPositions.addWidget(self.labelLowModelPositionNarrow)

        self.labelLowModelPositionStandard = QLabel(self.widgetLowModelRange)
        self.labelLowModelPositionStandard.setObjectName(u"labelLowModelPositionStandard")
        sizePolicy.setHeightForWidth(self.labelLowModelPositionStandard.sizePolicy().hasHeightForWidth())
        self.labelLowModelPositionStandard.setSizePolicy(sizePolicy)
        self.labelLowModelPositionStandard.setAlignment(Qt.AlignCenter)

        self.layoutLowModelPositions.addWidget(self.labelLowModelPositionStandard)

        self.labelLowModelPositionWide = QLabel(self.widgetLowModelRange)
        self.labelLowModelPositionWide.setObjectName(u"labelLowModelPositionWide")
        sizePolicy.setHeightForWidth(self.labelLowModelPositionWide.sizePolicy().hasHeightForWidth())
        self.labelLowModelPositionWide.setSizePolicy(sizePolicy)
        self.labelLowModelPositionWide.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)

        self.layoutLowModelPositions.addWidget(self.labelLowModelPositionWide)

        self.layoutLowModelPositions.setStretch(0, 1)
        self.layoutLowModelPositions.setStretch(1, 1)
        self.layoutLowModelPositions.setStretch(2, 1)

        self.layoutLowModelRange.addLayout(self.layoutLowModelPositions)

        self.labelLowModelDescription = QLabel(self.widgetLowModelRange)
        self.labelLowModelDescription.setObjectName(u"labelLowModelDescription")
        self.labelLowModelDescription.setWordWrap(True)

        self.layoutLowModelRange.addWidget(self.labelLowModelDescription)


        self.formTranslation.setWidget(2, QFormLayout.ItemRole.FieldRole, self.widgetLowModelRange)

        self.labelConcurrency = QLabel(SettingsTranslationPage)
        self.labelConcurrency.setObjectName(u"labelConcurrency")

        self.formTranslation.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelConcurrency)

        self.spinConcurrency = QSpinBox(SettingsTranslationPage)
        self.spinConcurrency.setObjectName(u"spinConcurrency")
        self.spinConcurrency.setMinimum(1)
        self.spinConcurrency.setMaximum(256)
        self.spinConcurrency.setValue(4)

        self.formTranslation.setWidget(3, QFormLayout.ItemRole.FieldRole, self.spinConcurrency)


        self.retranslateUi(SettingsTranslationPage)

        QMetaObject.connectSlotsByName(SettingsTranslationPage)
    # setupUi

    def retranslateUi(self, SettingsTranslationPage):
        self.labelHighModel.setText(QCoreApplication.translate("SettingsTranslationPage", u"\u9ad8\u30e2\u30c7\u30eb", None))
        self.labelHighThinking.setText(QCoreApplication.translate("SettingsTranslationPage", u"\u601d\u8003", None))
        self.labelLowModel.setText(QCoreApplication.translate("SettingsTranslationPage", u"\u4f4e\u30e2\u30c7\u30eb", None))
        self.labelLowThinking.setText(QCoreApplication.translate("SettingsTranslationPage", u"\u601d\u8003", None))
        self.labelLowModelRange.setText(QCoreApplication.translate("SettingsTranslationPage", u"\u4f4e\u30e2\u30c7\u30eb\u3092\u4f7f\u3046\u7bc4\u56f2", None))
        self.labelLowModelPositionNarrow.setText(QCoreApplication.translate("SettingsTranslationPage", u"\u72ed\u3044", None))
        self.labelLowModelPositionStandard.setText(QCoreApplication.translate("SettingsTranslationPage", u"\u6a19\u6e96", None))
        self.labelLowModelPositionWide.setText(QCoreApplication.translate("SettingsTranslationPage", u"\u5e83\u3044", None))
        self.labelLowModelDescription.setText(QCoreApplication.translate("SettingsTranslationPage", u"4\u6587\u5b57\u4ee5\u4e0b\u306e\u5909\u66f4\u3001\u307e\u305f\u306f12\u6587\u5b57\u4ee5\u4e0b\u304b\u3064\u985e\u4f3c\u5ea690%\u4ee5\u4e0a\u3092\u4f4e\u3078", None))
        self.labelConcurrency.setText(QCoreApplication.translate("SettingsTranslationPage", u"\u540c\u6642\u30ea\u30af\u30a8\u30b9\u30c8\u6570", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SettingsTranslationPage
