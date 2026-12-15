# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ThumbnailDialog.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDialog,
    QDoubleSpinBox, QFontComboBox, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QListWidget, QListWidgetItem,
    QPushButton, QSizePolicy, QSpacerItem, QSpinBox,
    QSplitter, QStackedWidget, QToolButton, QVBoxLayout,
    QWidget)

class Ui_ThumbnailDialog(object):
    def setupUi(self, ThumbnailDialog):
        if not ThumbnailDialog.objectName():
            ThumbnailDialog.setObjectName(u"ThumbnailDialog")
        ThumbnailDialog.resize(1000, 720)
        self.layoutMain = QVBoxLayout(ThumbnailDialog)
        self.layoutMain.setObjectName(u"layoutMain")
        self.editorSplitter = QSplitter(ThumbnailDialog)
        self.editorSplitter.setObjectName(u"editorSplitter")
        self.editorSplitter.setOrientation(Qt.Orientation.Horizontal)
        self.editorSplitter.setChildrenCollapsible(False)
        self.tools = QWidget(self.editorSplitter)
        self.tools.setObjectName(u"tools")
        self.tools.setMinimumSize(QSize(48, 0))
        self.tools.setMaximumSize(QSize(48, 16777215))
        self.layoutTools = QVBoxLayout(self.tools)
        self.layoutTools.setObjectName(u"layoutTools")
        self.layoutTools.setContentsMargins(6, 6, 6, 6)
        self.toolsHeading = QLabel(self.tools)
        self.toolsHeading.setObjectName(u"toolsHeading")

        self.layoutTools.addWidget(self.toolsHeading)

        self.buttonMove = QPushButton(self.tools)
        self.buttonMove.setObjectName(u"buttonMove")
        self.buttonMove.setCheckable(True)

        self.layoutTools.addWidget(self.buttonMove)

        self.buttonScale = QPushButton(self.tools)
        self.buttonScale.setObjectName(u"buttonScale")
        self.buttonScale.setCheckable(True)

        self.layoutTools.addWidget(self.buttonScale)

        self.buttonImageSize = QPushButton(self.tools)
        self.buttonImageSize.setObjectName(u"buttonImageSize")
        self.buttonImageSize.setCheckable(True)

        self.layoutTools.addWidget(self.buttonImageSize)

        self.buttonRotate = QPushButton(self.tools)
        self.buttonRotate.setObjectName(u"buttonRotate")
        self.buttonRotate.setCheckable(True)

        self.layoutTools.addWidget(self.buttonRotate)

        self.buttonAlign = QPushButton(self.tools)
        self.buttonAlign.setObjectName(u"buttonAlign")
        self.buttonAlign.setCheckable(True)

        self.layoutTools.addWidget(self.buttonAlign)

        self.buttonCrop = QPushButton(self.tools)
        self.buttonCrop.setObjectName(u"buttonCrop")
        self.buttonCrop.setCheckable(True)

        self.layoutTools.addWidget(self.buttonCrop)

        self.buttonText = QPushButton(self.tools)
        self.buttonText.setObjectName(u"buttonText")
        self.buttonText.setCheckable(True)

        self.layoutTools.addWidget(self.buttonText)

        self.addHeading = QLabel(self.tools)
        self.addHeading.setObjectName(u"addHeading")

        self.layoutTools.addWidget(self.addHeading)

        self.buttonAddImage = QPushButton(self.tools)
        self.buttonAddImage.setObjectName(u"buttonAddImage")

        self.layoutTools.addWidget(self.buttonAddImage)

        self.toolsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutTools.addItem(self.toolsSpacer)

        self.buttonReset = QPushButton(self.tools)
        self.buttonReset.setObjectName(u"buttonReset")

        self.layoutTools.addWidget(self.buttonReset)

        self.editorSplitter.addWidget(self.tools)
        self.previewHost = QWidget(self.editorSplitter)
        self.previewHost.setObjectName(u"previewHost")
        self.previewHost.setMinimumSize(QSize(240, 240))
        self.layoutPreview = QVBoxLayout(self.previewHost)
        self.layoutPreview.setObjectName(u"layoutPreview")
        self.layoutPreview.setContentsMargins(0, 0, 0, 0)
        self.editorSplitter.addWidget(self.previewHost)
        self.inspectorSplitter = QSplitter(self.editorSplitter)
        self.inspectorSplitter.setObjectName(u"inspectorSplitter")
        self.inspectorSplitter.setMinimumSize(QSize(260, 0))
        self.inspectorSplitter.setOrientation(Qt.Orientation.Vertical)
        self.inspectorSplitter.setChildrenCollapsible(False)
        self.toolSettings = QGroupBox(self.inspectorSplitter)
        self.toolSettings.setObjectName(u"toolSettings")
        self.toolSettingsLayout = QVBoxLayout(self.toolSettings)
        self.toolSettingsLayout.setObjectName(u"toolSettingsLayout")
        self.toolSettingsStack = QStackedWidget(self.toolSettings)
        self.toolSettingsStack.setObjectName(u"toolSettingsStack")
        self.imageSizeOptions = QWidget()
        self.imageSizeOptions.setObjectName(u"imageSizeOptions")
        self.imageSizeOptionsLayout = QVBoxLayout(self.imageSizeOptions)
        self.imageSizeOptionsLayout.setObjectName(u"imageSizeOptionsLayout")
        self.imageWidthRow = QHBoxLayout()
        self.imageWidthRow.setObjectName(u"imageWidthRow")
        self.imageWidthLabel = QLabel(self.imageSizeOptions)
        self.imageWidthLabel.setObjectName(u"imageWidthLabel")

        self.imageWidthRow.addWidget(self.imageWidthLabel)

        self.spinImageWidth = QSpinBox(self.imageSizeOptions)
        self.spinImageWidth.setObjectName(u"spinImageWidth")
        self.spinImageWidth.setMinimum(1)
        self.spinImageWidth.setMaximum(4096)

        self.imageWidthRow.addWidget(self.spinImageWidth)


        self.imageSizeOptionsLayout.addLayout(self.imageWidthRow)

        self.imageHeightRow = QHBoxLayout()
        self.imageHeightRow.setObjectName(u"imageHeightRow")
        self.imageHeightLabel = QLabel(self.imageSizeOptions)
        self.imageHeightLabel.setObjectName(u"imageHeightLabel")

        self.imageHeightRow.addWidget(self.imageHeightLabel)

        self.spinImageHeight = QSpinBox(self.imageSizeOptions)
        self.spinImageHeight.setObjectName(u"spinImageHeight")
        self.spinImageHeight.setMinimum(1)
        self.spinImageHeight.setMaximum(4096)

        self.imageHeightRow.addWidget(self.spinImageHeight)


        self.imageSizeOptionsLayout.addLayout(self.imageHeightRow)

        self.checkImageRatio = QCheckBox(self.imageSizeOptions)
        self.checkImageRatio.setObjectName(u"checkImageRatio")
        self.checkImageRatio.setChecked(True)

        self.imageSizeOptionsLayout.addWidget(self.checkImageRatio)

        self.imageXRow = QHBoxLayout()
        self.imageXRow.setObjectName(u"imageXRow")
        self.imageXLabel = QLabel(self.imageSizeOptions)
        self.imageXLabel.setObjectName(u"imageXLabel")

        self.imageXRow.addWidget(self.imageXLabel)

        self.spinImageX = QSpinBox(self.imageSizeOptions)
        self.spinImageX.setObjectName(u"spinImageX")
        self.spinImageX.setMinimum(-100000)
        self.spinImageX.setMaximum(100000)

        self.imageXRow.addWidget(self.spinImageX)


        self.imageSizeOptionsLayout.addLayout(self.imageXRow)

        self.imageYRow = QHBoxLayout()
        self.imageYRow.setObjectName(u"imageYRow")
        self.imageYLabel = QLabel(self.imageSizeOptions)
        self.imageYLabel.setObjectName(u"imageYLabel")

        self.imageYRow.addWidget(self.imageYLabel)

        self.spinImageY = QSpinBox(self.imageSizeOptions)
        self.spinImageY.setObjectName(u"spinImageY")
        self.spinImageY.setMinimum(-100000)
        self.spinImageY.setMaximum(100000)

        self.imageYRow.addWidget(self.spinImageY)


        self.imageSizeOptionsLayout.addLayout(self.imageYRow)

        self.buttonApplyImageSize = QPushButton(self.imageSizeOptions)
        self.buttonApplyImageSize.setObjectName(u"buttonApplyImageSize")

        self.imageSizeOptionsLayout.addWidget(self.buttonApplyImageSize)

        self.imageSizeSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.imageSizeOptionsLayout.addItem(self.imageSizeSpacer)

        self.toolSettingsStack.addWidget(self.imageSizeOptions)
        self.moveOptions = QWidget()
        self.moveOptions.setObjectName(u"moveOptions")
        self.moveOptionsPageLayout = QVBoxLayout(self.moveOptions)
        self.moveOptionsPageLayout.setObjectName(u"moveOptionsPageLayout")
        self.moveOptionsLayout = QVBoxLayout()
        self.moveOptionsLayout.setObjectName(u"moveOptionsLayout")
        self.transformField0 = QHBoxLayout()
        self.transformField0.setObjectName(u"transformField0")
        self.labelX = QLabel(self.moveOptions)
        self.labelX.setObjectName(u"labelX")

        self.transformField0.addWidget(self.labelX)

        self.spinX = QDoubleSpinBox(self.moveOptions)
        self.spinX.setObjectName(u"spinX")
        self.spinX.setDecimals(1)
        self.spinX.setMinimum(-100000.000000000000000)
        self.spinX.setMaximum(100000.000000000000000)
        self.spinX.setValue(0.000000000000000)

        self.transformField0.addWidget(self.spinX)


        self.moveOptionsLayout.addLayout(self.transformField0)

        self.transformField1 = QHBoxLayout()
        self.transformField1.setObjectName(u"transformField1")
        self.labelY = QLabel(self.moveOptions)
        self.labelY.setObjectName(u"labelY")

        self.transformField1.addWidget(self.labelY)

        self.spinY = QDoubleSpinBox(self.moveOptions)
        self.spinY.setObjectName(u"spinY")
        self.spinY.setDecimals(1)
        self.spinY.setMinimum(-100000.000000000000000)
        self.spinY.setMaximum(100000.000000000000000)
        self.spinY.setValue(0.000000000000000)

        self.transformField1.addWidget(self.spinY)


        self.moveOptionsLayout.addLayout(self.transformField1)


        self.moveOptionsPageLayout.addLayout(self.moveOptionsLayout)

        self.moveOptionsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.moveOptionsPageLayout.addItem(self.moveOptionsSpacer)

        self.toolSettingsStack.addWidget(self.moveOptions)
        self.scaleOptions = QWidget()
        self.scaleOptions.setObjectName(u"scaleOptions")
        self.scaleOptionsPageLayout = QVBoxLayout(self.scaleOptions)
        self.scaleOptionsPageLayout.setObjectName(u"scaleOptionsPageLayout")
        self.interpolationRow = QHBoxLayout()
        self.interpolationRow.setObjectName(u"interpolationRow")
        self.interpolationLabel = QLabel(self.scaleOptions)
        self.interpolationLabel.setObjectName(u"interpolationLabel")

        self.interpolationRow.addWidget(self.interpolationLabel)

        self.comboInterpolation = QComboBox(self.scaleOptions)
        self.comboInterpolation.addItem("")
        self.comboInterpolation.addItem("")
        self.comboInterpolation.addItem("")
        self.comboInterpolation.addItem("")
        self.comboInterpolation.addItem("")
        self.comboInterpolation.addItem("")
        self.comboInterpolation.addItem("")
        self.comboInterpolation.addItem("")
        self.comboInterpolation.setObjectName(u"comboInterpolation")

        self.interpolationRow.addWidget(self.comboInterpolation)


        self.scaleOptionsPageLayout.addLayout(self.interpolationRow)

        self.scaleOptionsLayout = QVBoxLayout()
        self.scaleOptionsLayout.setObjectName(u"scaleOptionsLayout")
        self.geometryLayout = QVBoxLayout()
        self.geometryLayout.setObjectName(u"geometryLayout")
        self.transformField2 = QHBoxLayout()
        self.transformField2.setObjectName(u"transformField2")
        self.labelWidth = QLabel(self.scaleOptions)
        self.labelWidth.setObjectName(u"labelWidth")

        self.transformField2.addWidget(self.labelWidth)

        self.spinWidth = QDoubleSpinBox(self.scaleOptions)
        self.spinWidth.setObjectName(u"spinWidth")
        self.spinWidth.setDecimals(1)
        self.spinWidth.setMinimum(0.100000000000000)
        self.spinWidth.setMaximum(100000.000000000000000)
        self.spinWidth.setValue(640.000000000000000)

        self.transformField2.addWidget(self.spinWidth)


        self.geometryLayout.addLayout(self.transformField2)

        self.transformField3 = QHBoxLayout()
        self.transformField3.setObjectName(u"transformField3")
        self.labelHeight = QLabel(self.scaleOptions)
        self.labelHeight.setObjectName(u"labelHeight")

        self.transformField3.addWidget(self.labelHeight)

        self.spinHeight = QDoubleSpinBox(self.scaleOptions)
        self.spinHeight.setObjectName(u"spinHeight")
        self.spinHeight.setDecimals(1)
        self.spinHeight.setMinimum(0.100000000000000)
        self.spinHeight.setMaximum(100000.000000000000000)
        self.spinHeight.setValue(480.000000000000000)

        self.transformField3.addWidget(self.spinHeight)


        self.geometryLayout.addLayout(self.transformField3)

        self.checkRatio = QCheckBox(self.scaleOptions)
        self.checkRatio.setObjectName(u"checkRatio")
        self.checkRatio.setChecked(True)

        self.geometryLayout.addWidget(self.checkRatio)


        self.scaleOptionsLayout.addLayout(self.geometryLayout)


        self.scaleOptionsPageLayout.addLayout(self.scaleOptionsLayout)

        self.scaleOptionsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.scaleOptionsPageLayout.addItem(self.scaleOptionsSpacer)

        self.toolSettingsStack.addWidget(self.scaleOptions)
        self.rotationOptions = QWidget()
        self.rotationOptions.setObjectName(u"rotationOptions")
        self.rotationOptionsPageLayout = QVBoxLayout(self.rotationOptions)
        self.rotationOptionsPageLayout.setObjectName(u"rotationOptionsPageLayout")
        self.rotationOptionsLayout = QVBoxLayout()
        self.rotationOptionsLayout.setObjectName(u"rotationOptionsLayout")
        self.rotationRow = QHBoxLayout()
        self.rotationRow.setObjectName(u"rotationRow")
        self.labelRotation = QLabel(self.rotationOptions)
        self.labelRotation.setObjectName(u"labelRotation")

        self.rotationRow.addWidget(self.labelRotation)

        self.spinRotation = QDoubleSpinBox(self.rotationOptions)
        self.spinRotation.setObjectName(u"spinRotation")
        self.spinRotation.setDecimals(1)
        self.spinRotation.setMinimum(-360.000000000000000)
        self.spinRotation.setMaximum(360.000000000000000)

        self.rotationRow.addWidget(self.spinRotation)


        self.rotationOptionsLayout.addLayout(self.rotationRow)

        self.rotationActions = QWidget(self.rotationOptions)
        self.rotationActions.setObjectName(u"rotationActions")
        self.rotationActionsLayout = QHBoxLayout(self.rotationActions)
        self.rotationActionsLayout.setObjectName(u"rotationActionsLayout")
        self.rotationActionsLayout.setContentsMargins(0, 0, 0, 0)
        self.buttonRotateLeft = QPushButton(self.rotationActions)
        self.buttonRotateLeft.setObjectName(u"buttonRotateLeft")

        self.rotationActionsLayout.addWidget(self.buttonRotateLeft)

        self.buttonRotateRight = QPushButton(self.rotationActions)
        self.buttonRotateRight.setObjectName(u"buttonRotateRight")

        self.rotationActionsLayout.addWidget(self.buttonRotateRight)


        self.rotationOptionsLayout.addWidget(self.rotationActions)


        self.rotationOptionsPageLayout.addLayout(self.rotationOptionsLayout)

        self.rotationOptionsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.rotationOptionsPageLayout.addItem(self.rotationOptionsSpacer)

        self.toolSettingsStack.addWidget(self.rotationOptions)
        self.alignmentOptions = QWidget()
        self.alignmentOptions.setObjectName(u"alignmentOptions")
        self.alignmentOptionsPageLayout = QVBoxLayout(self.alignmentOptions)
        self.alignmentOptionsPageLayout.setObjectName(u"alignmentOptionsPageLayout")
        self.alignmentActionsLayout = QHBoxLayout()
        self.alignmentActionsLayout.setObjectName(u"alignmentActionsLayout")
        self.buttonAlignLeft = QToolButton(self.alignmentOptions)
        self.buttonAlignLeft.setObjectName(u"buttonAlignLeft")
        self.buttonAlignLeft.setIconSize(QSize(24, 24))

        self.alignmentActionsLayout.addWidget(self.buttonAlignLeft)

        self.buttonAlignCenterHorizontal = QToolButton(self.alignmentOptions)
        self.buttonAlignCenterHorizontal.setObjectName(u"buttonAlignCenterHorizontal")
        self.buttonAlignCenterHorizontal.setIconSize(QSize(24, 24))

        self.alignmentActionsLayout.addWidget(self.buttonAlignCenterHorizontal)

        self.buttonAlignRight = QToolButton(self.alignmentOptions)
        self.buttonAlignRight.setObjectName(u"buttonAlignRight")
        self.buttonAlignRight.setIconSize(QSize(24, 24))

        self.alignmentActionsLayout.addWidget(self.buttonAlignRight)

        self.buttonAlignTop = QToolButton(self.alignmentOptions)
        self.buttonAlignTop.setObjectName(u"buttonAlignTop")
        self.buttonAlignTop.setIconSize(QSize(24, 24))

        self.alignmentActionsLayout.addWidget(self.buttonAlignTop)

        self.buttonAlignCenterVertical = QToolButton(self.alignmentOptions)
        self.buttonAlignCenterVertical.setObjectName(u"buttonAlignCenterVertical")
        self.buttonAlignCenterVertical.setIconSize(QSize(24, 24))

        self.alignmentActionsLayout.addWidget(self.buttonAlignCenterVertical)

        self.buttonAlignBottom = QToolButton(self.alignmentOptions)
        self.buttonAlignBottom.setObjectName(u"buttonAlignBottom")
        self.buttonAlignBottom.setIconSize(QSize(24, 24))

        self.alignmentActionsLayout.addWidget(self.buttonAlignBottom)


        self.alignmentOptionsPageLayout.addLayout(self.alignmentActionsLayout)

        self.alignmentOptionsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.alignmentOptionsPageLayout.addItem(self.alignmentOptionsSpacer)

        self.toolSettingsStack.addWidget(self.alignmentOptions)
        self.cropOptions = QWidget()
        self.cropOptions.setObjectName(u"cropOptions")
        self.cropOptionsPageLayout = QVBoxLayout(self.cropOptions)
        self.cropOptionsPageLayout.setObjectName(u"cropOptionsPageLayout")
        self.cropOptionsLayout = QVBoxLayout()
        self.cropOptionsLayout.setObjectName(u"cropOptionsLayout")
        self.cropHint = QLabel(self.cropOptions)
        self.cropHint.setObjectName(u"cropHint")
        self.cropHint.setWordWrap(True)

        self.cropOptionsLayout.addWidget(self.cropHint)

        self.buttonCommitCrop = QPushButton(self.cropOptions)
        self.buttonCommitCrop.setObjectName(u"buttonCommitCrop")

        self.cropOptionsLayout.addWidget(self.buttonCommitCrop)

        self.buttonCancelCrop = QPushButton(self.cropOptions)
        self.buttonCancelCrop.setObjectName(u"buttonCancelCrop")

        self.cropOptionsLayout.addWidget(self.buttonCancelCrop)


        self.cropOptionsPageLayout.addLayout(self.cropOptionsLayout)

        self.cropOptionsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.cropOptionsPageLayout.addItem(self.cropOptionsSpacer)

        self.toolSettingsStack.addWidget(self.cropOptions)
        self.textOptions = QWidget()
        self.textOptions.setObjectName(u"textOptions")
        self.textOptionsPageLayout = QVBoxLayout(self.textOptions)
        self.textOptionsPageLayout.setObjectName(u"textOptionsPageLayout")
        self.textToolHint = QLabel(self.textOptions)
        self.textToolHint.setObjectName(u"textToolHint")
        self.textToolHint.setWordWrap(True)

        self.textOptionsPageLayout.addWidget(self.textToolHint)

        self.textSettings = QGroupBox(self.textOptions)
        self.textSettings.setObjectName(u"textSettings")
        self.textSettingsLayout = QVBoxLayout(self.textSettings)
        self.textSettingsLayout.setObjectName(u"textSettingsLayout")
        self.textRow = QHBoxLayout()
        self.textRow.setObjectName(u"textRow")
        self.textRowLabel = QLabel(self.textSettings)
        self.textRowLabel.setObjectName(u"textRowLabel")

        self.textRow.addWidget(self.textRowLabel)

        self.editText = QLineEdit(self.textSettings)
        self.editText.setObjectName(u"editText")

        self.textRow.addWidget(self.editText)


        self.textSettingsLayout.addLayout(self.textRow)

        self.fontRow = QHBoxLayout()
        self.fontRow.setObjectName(u"fontRow")
        self.fontRowLabel = QLabel(self.textSettings)
        self.fontRowLabel.setObjectName(u"fontRowLabel")

        self.fontRow.addWidget(self.fontRowLabel)

        self.comboFont = QFontComboBox(self.textSettings)
        self.comboFont.setObjectName(u"comboFont")

        self.fontRow.addWidget(self.comboFont)


        self.textSettingsLayout.addLayout(self.fontRow)

        self.fontSizeRow = QHBoxLayout()
        self.fontSizeRow.setObjectName(u"fontSizeRow")
        self.fontSizeRowLabel = QLabel(self.textSettings)
        self.fontSizeRowLabel.setObjectName(u"fontSizeRowLabel")

        self.fontSizeRow.addWidget(self.fontSizeRowLabel)

        self.spinFontSize = QDoubleSpinBox(self.textSettings)
        self.spinFontSize.setObjectName(u"spinFontSize")
        self.spinFontSize.setDecimals(1)
        self.spinFontSize.setMinimum(4.000000000000000)
        self.spinFontSize.setMaximum(1000.000000000000000)
        self.spinFontSize.setValue(48.000000000000000)

        self.fontSizeRow.addWidget(self.spinFontSize)


        self.textSettingsLayout.addLayout(self.fontSizeRow)

        self.textColors = QHBoxLayout()
        self.textColors.setObjectName(u"textColors")
        self.buttonTextColor = QPushButton(self.textSettings)
        self.buttonTextColor.setObjectName(u"buttonTextColor")

        self.textColors.addWidget(self.buttonTextColor)

        self.buttonOutlineColor = QPushButton(self.textSettings)
        self.buttonOutlineColor.setObjectName(u"buttonOutlineColor")

        self.textColors.addWidget(self.buttonOutlineColor)


        self.textSettingsLayout.addLayout(self.textColors)

        self.outlineRow = QHBoxLayout()
        self.outlineRow.setObjectName(u"outlineRow")
        self.outlineRowLabel = QLabel(self.textSettings)
        self.outlineRowLabel.setObjectName(u"outlineRowLabel")

        self.outlineRow.addWidget(self.outlineRowLabel)

        self.spinOutline = QDoubleSpinBox(self.textSettings)
        self.spinOutline.setObjectName(u"spinOutline")
        self.spinOutline.setDecimals(1)
        self.spinOutline.setMinimum(0.000000000000000)
        self.spinOutline.setMaximum(50.000000000000000)
        self.spinOutline.setValue(2.000000000000000)

        self.outlineRow.addWidget(self.spinOutline)


        self.textSettingsLayout.addLayout(self.outlineRow)


        self.textOptionsPageLayout.addWidget(self.textSettings)

        self.textOptionsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.textOptionsPageLayout.addItem(self.textOptionsSpacer)

        self.toolSettingsStack.addWidget(self.textOptions)

        self.toolSettingsLayout.addWidget(self.toolSettingsStack)

        self.inspectorSplitter.addWidget(self.toolSettings)
        self.layersGroup = QGroupBox(self.inspectorSplitter)
        self.layersGroup.setObjectName(u"layersGroup")
        self.layersGroupLayout = QVBoxLayout(self.layersGroup)
        self.layersGroupLayout.setObjectName(u"layersGroupLayout")
        self.opacityRow = QHBoxLayout()
        self.opacityRow.setSpacing(0)
        self.opacityRow.setObjectName(u"opacityRow")
        self.opacityRowLabel = QLabel(self.layersGroup)
        self.opacityRowLabel.setObjectName(u"opacityRowLabel")

        self.opacityRow.addWidget(self.opacityRowLabel)

        self.opacityScrubberLayout = QHBoxLayout()
        self.opacityScrubberLayout.setObjectName(u"opacityScrubberLayout")

        self.opacityRow.addLayout(self.opacityScrubberLayout)

        self.buttonOpacityMinus = QToolButton(self.layersGroup)
        self.buttonOpacityMinus.setObjectName(u"buttonOpacityMinus")

        self.opacityRow.addWidget(self.buttonOpacityMinus)

        self.buttonOpacityPlus = QToolButton(self.layersGroup)
        self.buttonOpacityPlus.setObjectName(u"buttonOpacityPlus")

        self.opacityRow.addWidget(self.buttonOpacityPlus)


        self.layersGroupLayout.addLayout(self.opacityRow)

        self.listLayers = QListWidget(self.layersGroup)
        self.listLayers.setObjectName(u"listLayers")

        self.layersGroupLayout.addWidget(self.listLayers)

        self.layerActions = QHBoxLayout()
        self.layerActions.setObjectName(u"layerActions")
        self.buttonLayerUp = QPushButton(self.layersGroup)
        self.buttonLayerUp.setObjectName(u"buttonLayerUp")

        self.layerActions.addWidget(self.buttonLayerUp)

        self.buttonLayerDown = QPushButton(self.layersGroup)
        self.buttonLayerDown.setObjectName(u"buttonLayerDown")

        self.layerActions.addWidget(self.buttonLayerDown)

        self.buttonRemoveLayer = QPushButton(self.layersGroup)
        self.buttonRemoveLayer.setObjectName(u"buttonRemoveLayer")

        self.layerActions.addWidget(self.buttonRemoveLayer)


        self.layersGroupLayout.addLayout(self.layerActions)

        self.inspectorSplitter.addWidget(self.layersGroup)
        self.editorSplitter.addWidget(self.inspectorSplitter)

        self.layoutMain.addWidget(self.editorSplitter)

        self.labelHelp = QLabel(ThumbnailDialog)
        self.labelHelp.setObjectName(u"labelHelp")

        self.layoutMain.addWidget(self.labelHelp)

        self.layoutFooter = QHBoxLayout()
        self.layoutFooter.setObjectName(u"layoutFooter")
        self.buttonGuideThumbnail = QPushButton(ThumbnailDialog)
        self.buttonGuideThumbnail.setObjectName(u"buttonGuideThumbnail")
        self.buttonGuideThumbnail.setAutoDefault(False)

        self.layoutFooter.addWidget(self.buttonGuideThumbnail)

        self.labelViewZoom = QLabel(ThumbnailDialog)
        self.labelViewZoom.setObjectName(u"labelViewZoom")

        self.layoutFooter.addWidget(self.labelViewZoom)

        self.buttonZoomOut = QPushButton(ThumbnailDialog)
        self.buttonZoomOut.setObjectName(u"buttonZoomOut")

        self.layoutFooter.addWidget(self.buttonZoomOut)

        self.spinViewZoom = QDoubleSpinBox(ThumbnailDialog)
        self.spinViewZoom.setObjectName(u"spinViewZoom")
        self.spinViewZoom.setDecimals(1)
        self.spinViewZoom.setMinimum(5.000000000000000)
        self.spinViewZoom.setMaximum(1600.000000000000000)
        self.spinViewZoom.setValue(100.000000000000000)

        self.layoutFooter.addWidget(self.spinViewZoom)

        self.buttonZoomIn = QPushButton(ThumbnailDialog)
        self.buttonZoomIn.setObjectName(u"buttonZoomIn")

        self.layoutFooter.addWidget(self.buttonZoomIn)

        self.buttonFit = QPushButton(ThumbnailDialog)
        self.buttonFit.setObjectName(u"buttonFit")

        self.layoutFooter.addWidget(self.buttonFit)

        self.footerSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutFooter.addItem(self.footerSpacer)

        self.buttonCancel = QPushButton(ThumbnailDialog)
        self.buttonCancel.setObjectName(u"buttonCancel")

        self.layoutFooter.addWidget(self.buttonCancel)

        self.buttonApply = QPushButton(ThumbnailDialog)
        self.buttonApply.setObjectName(u"buttonApply")

        self.layoutFooter.addWidget(self.buttonApply)


        self.layoutMain.addLayout(self.layoutFooter)


        self.retranslateUi(ThumbnailDialog)

        self.toolSettingsStack.setCurrentIndex(0)
        self.comboInterpolation.setCurrentIndex(3)


        QMetaObject.connectSlotsByName(ThumbnailDialog)
    # setupUi

    def retranslateUi(self, ThumbnailDialog):
        ThumbnailDialog.setWindowTitle(QCoreApplication.translate("ThumbnailDialog", u"\u30b5\u30e0\u30cd\u30a4\u30eb\u753b\u50cf\u306e\u52a0\u5de5", None))
        self.toolsHeading.setText(QCoreApplication.translate("ThumbnailDialog", u"\u9053\u5177", None))
        self.buttonMove.setText(QCoreApplication.translate("ThumbnailDialog", u"\u79fb\u52d5", None))
        self.buttonScale.setText(QCoreApplication.translate("ThumbnailDialog", u"\u62e1\u5927\u7e2e\u5c0f", None))
        self.buttonImageSize.setText(QCoreApplication.translate("ThumbnailDialog", u"\u30ad\u30e3\u30f3\u30d0\u30b9\u306e\u30b5\u30a4\u30ba\u5909\u66f4", None))
#if QT_CONFIG(tooltip)
        self.buttonImageSize.setToolTip(QCoreApplication.translate("ThumbnailDialog", u"\u30ad\u30e3\u30f3\u30d0\u30b9\u306e\u30b5\u30a4\u30ba\u5909\u66f4\uff1a\u30ad\u30e3\u30f3\u30d0\u30b9\u306e\u5e45\u30fb\u9ad8\u3055\u3068\u7bc4\u56f2\u306e\u4f4d\u7f6e\u3092\u5909\u66f4", None))
#endif // QT_CONFIG(tooltip)
        self.buttonRotate.setText(QCoreApplication.translate("ThumbnailDialog", u"\u56de\u8ee2", None))
        self.buttonAlign.setText(QCoreApplication.translate("ThumbnailDialog", u"\u6574\u5217", None))
        self.buttonCrop.setText(QCoreApplication.translate("ThumbnailDialog", u"\u5207\u308a\u629c\u304d", None))
        self.buttonText.setText(QCoreApplication.translate("ThumbnailDialog", u"\u6587\u5b57", None))
        self.addHeading.setText(QCoreApplication.translate("ThumbnailDialog", u"\u8ffd\u52a0", None))
        self.buttonAddImage.setText(QCoreApplication.translate("ThumbnailDialog", u"\u753b\u50cf\u2026", None))
        self.buttonReset.setText(QCoreApplication.translate("ThumbnailDialog", u"\u3059\u3079\u3066\u5143\u306b\u623b\u3059", None))
        self.toolSettings.setTitle("")
        self.imageWidthLabel.setText(QCoreApplication.translate("ThumbnailDialog", u"\u5e45", None))
        self.spinImageWidth.setSuffix(QCoreApplication.translate("ThumbnailDialog", u" px", None))
        self.imageHeightLabel.setText(QCoreApplication.translate("ThumbnailDialog", u"\u9ad8\u3055", None))
        self.spinImageHeight.setSuffix(QCoreApplication.translate("ThumbnailDialog", u" px", None))
        self.checkImageRatio.setText(QCoreApplication.translate("ThumbnailDialog", u"\u6bd4\u7387\u56fa\u5b9a", None))
        self.imageXLabel.setText(QCoreApplication.translate("ThumbnailDialog", u"\u6c34\u5e73\u4f4d\u7f6e", None))
        self.spinImageX.setSuffix(QCoreApplication.translate("ThumbnailDialog", u" px", None))
        self.imageYLabel.setText(QCoreApplication.translate("ThumbnailDialog", u"\u5782\u76f4\u4f4d\u7f6e", None))
        self.spinImageY.setSuffix(QCoreApplication.translate("ThumbnailDialog", u" px", None))
        self.buttonApplyImageSize.setText(QCoreApplication.translate("ThumbnailDialog", u"\u30b5\u30a4\u30ba\u5909\u66f4\u3092\u9069\u7528", None))
        self.labelX.setText(QCoreApplication.translate("ThumbnailDialog", u"X", None))
        self.spinX.setSuffix("")
        self.labelY.setText(QCoreApplication.translate("ThumbnailDialog", u"Y", None))
        self.spinY.setSuffix("")
        self.interpolationLabel.setText(QCoreApplication.translate("ThumbnailDialog", u"\u88dc\u9593\u65b9\u5f0f", None))
        self.comboInterpolation.setItemText(0, QCoreApplication.translate("ThumbnailDialog", u"\u6700\u8fd1\u508d\u6cd5", None))
        self.comboInterpolation.setItemText(1, QCoreApplication.translate("ThumbnailDialog", u"\u30d0\u30a4\u30ea\u30cb\u30a2", None))
        self.comboInterpolation.setItemText(2, QCoreApplication.translate("ThumbnailDialog", u"\u30d0\u30a4\u30ad\u30e5\u30fc\u30d3\u30c3\u30af", None))
        self.comboInterpolation.setItemText(3, QCoreApplication.translate("ThumbnailDialog", u"Lanczos", None))
        self.comboInterpolation.setItemText(4, QCoreApplication.translate("ThumbnailDialog", u"BOX", None))
        self.comboInterpolation.setItemText(5, QCoreApplication.translate("ThumbnailDialog", u"HAMMING", None))
        self.comboInterpolation.setItemText(6, QCoreApplication.translate("ThumbnailDialog", u"MKS2021", None))
        self.comboInterpolation.setItemText(7, QCoreApplication.translate("ThumbnailDialog", u"\u9762\u7a4d\u5e73\u5747", None))

        self.labelWidth.setText(QCoreApplication.translate("ThumbnailDialog", u"\u5e45", None))
        self.spinWidth.setSuffix("")
        self.labelHeight.setText(QCoreApplication.translate("ThumbnailDialog", u"\u9ad8\u3055", None))
        self.spinHeight.setSuffix("")
        self.checkRatio.setText(QCoreApplication.translate("ThumbnailDialog", u"\u6bd4\u7387\u56fa\u5b9a", None))
        self.labelRotation.setText(QCoreApplication.translate("ThumbnailDialog", u"\u89d2\u5ea6", None))
#if QT_CONFIG(tooltip)
        self.spinRotation.setToolTip(QCoreApplication.translate("ThumbnailDialog", u"\u6b63\u306e\u89d2\u5ea6\u3067\u53f3\u56de\u8ee2\u3001\u8ca0\u306e\u89d2\u5ea6\u3067\u5de6\u56de\u8ee2", None))
#endif // QT_CONFIG(tooltip)
        self.spinRotation.setSuffix(QCoreApplication.translate("ThumbnailDialog", u"\u00b0", None))
        self.buttonRotateLeft.setText(QCoreApplication.translate("ThumbnailDialog", u"\u5de6\u306b90\u5ea6\u56de\u8ee2", None))
        self.buttonRotateRight.setText(QCoreApplication.translate("ThumbnailDialog", u"\u53f3\u306b90\u5ea6\u56de\u8ee2", None))
#if QT_CONFIG(tooltip)
        self.buttonAlignLeft.setToolTip(QCoreApplication.translate("ThumbnailDialog", u"\u5de6\u5bc4\u305b", None))
#endif // QT_CONFIG(tooltip)
        self.buttonAlignLeft.setText(QCoreApplication.translate("ThumbnailDialog", u"\u5de6\u5bc4\u305b", None))
#if QT_CONFIG(tooltip)
        self.buttonAlignCenterHorizontal.setToolTip(QCoreApplication.translate("ThumbnailDialog", u"\u6c34\u5e73\u4e2d\u592e", None))
#endif // QT_CONFIG(tooltip)
        self.buttonAlignCenterHorizontal.setText(QCoreApplication.translate("ThumbnailDialog", u"\u6c34\u5e73\u4e2d\u592e", None))
#if QT_CONFIG(tooltip)
        self.buttonAlignRight.setToolTip(QCoreApplication.translate("ThumbnailDialog", u"\u53f3\u5bc4\u305b", None))
#endif // QT_CONFIG(tooltip)
        self.buttonAlignRight.setText(QCoreApplication.translate("ThumbnailDialog", u"\u53f3\u5bc4\u305b", None))
#if QT_CONFIG(tooltip)
        self.buttonAlignTop.setToolTip(QCoreApplication.translate("ThumbnailDialog", u"\u4e0a\u5bc4\u305b", None))
#endif // QT_CONFIG(tooltip)
        self.buttonAlignTop.setText(QCoreApplication.translate("ThumbnailDialog", u"\u4e0a\u5bc4\u305b", None))
#if QT_CONFIG(tooltip)
        self.buttonAlignCenterVertical.setToolTip(QCoreApplication.translate("ThumbnailDialog", u"\u5782\u76f4\u4e2d\u592e", None))
#endif // QT_CONFIG(tooltip)
        self.buttonAlignCenterVertical.setText(QCoreApplication.translate("ThumbnailDialog", u"\u5782\u76f4\u4e2d\u592e", None))
#if QT_CONFIG(tooltip)
        self.buttonAlignBottom.setToolTip(QCoreApplication.translate("ThumbnailDialog", u"\u4e0b\u5bc4\u305b", None))
#endif // QT_CONFIG(tooltip)
        self.buttonAlignBottom.setText(QCoreApplication.translate("ThumbnailDialog", u"\u4e0b\u5bc4\u305b", None))
        self.cropHint.setText(QCoreApplication.translate("ThumbnailDialog", u"\u7bc4\u56f2\u3092\u30c9\u30e9\u30c3\u30b0\u3057\u3066\u78ba\u5b9a", None))
        self.buttonCommitCrop.setText(QCoreApplication.translate("ThumbnailDialog", u"\u78ba\u5b9a", None))
        self.buttonCancelCrop.setText(QCoreApplication.translate("ThumbnailDialog", u"\u53d6\u6d88", None))
        self.textToolHint.setText(QCoreApplication.translate("ThumbnailDialog", u"\u30ad\u30e3\u30f3\u30d0\u30b9\u3092\u30af\u30ea\u30c3\u30af\u3057\u3066\u6587\u5b57\u3092\u8ffd\u52a0", None))
        self.textSettings.setTitle(QCoreApplication.translate("ThumbnailDialog", u"\u6587\u5b57", None))
        self.textRowLabel.setText(QCoreApplication.translate("ThumbnailDialog", u"\u5185\u5bb9", None))
        self.fontRowLabel.setText(QCoreApplication.translate("ThumbnailDialog", u"\u30d5\u30a9\u30f3\u30c8", None))
        self.fontSizeRowLabel.setText(QCoreApplication.translate("ThumbnailDialog", u"\u30b5\u30a4\u30ba", None))
        self.spinFontSize.setSuffix(QCoreApplication.translate("ThumbnailDialog", u" px", None))
        self.buttonTextColor.setText(QCoreApplication.translate("ThumbnailDialog", u"\u6587\u5b57\u8272", None))
        self.buttonOutlineColor.setText(QCoreApplication.translate("ThumbnailDialog", u"\u7e01\u53d6\u308a\u8272", None))
        self.outlineRowLabel.setText(QCoreApplication.translate("ThumbnailDialog", u"\u7e01\u53d6\u308a\u5e45", None))
        self.spinOutline.setSuffix(QCoreApplication.translate("ThumbnailDialog", u" px", None))
        self.layersGroup.setTitle(QCoreApplication.translate("ThumbnailDialog", u"\u30ec\u30a4\u30e4\u30fc\uff08\u4e0a\u307b\u3069\u624b\u524d\uff09", None))
        self.opacityRowLabel.setText(QCoreApplication.translate("ThumbnailDialog", u"\u4e0d\u900f\u660e\u5ea6", None))
#if QT_CONFIG(tooltip)
        self.buttonOpacityMinus.setToolTip(QCoreApplication.translate("ThumbnailDialog", u"\u4e0d\u900f\u660e\u5ea6\u30921%\u4e0b\u3052\u308b", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.buttonOpacityMinus.setAccessibleName(QCoreApplication.translate("ThumbnailDialog", u"\u4e0d\u900f\u660e\u5ea6\u30921%\u4e0b\u3052\u308b", None))
#endif // QT_CONFIG(accessibility)
        self.buttonOpacityMinus.setText(QCoreApplication.translate("ThumbnailDialog", u"\u2212", None))
#if QT_CONFIG(tooltip)
        self.buttonOpacityPlus.setToolTip(QCoreApplication.translate("ThumbnailDialog", u"\u4e0d\u900f\u660e\u5ea6\u30921%\u4e0a\u3052\u308b", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.buttonOpacityPlus.setAccessibleName(QCoreApplication.translate("ThumbnailDialog", u"\u4e0d\u900f\u660e\u5ea6\u30921%\u4e0a\u3052\u308b", None))
#endif // QT_CONFIG(accessibility)
        self.buttonOpacityPlus.setText(QCoreApplication.translate("ThumbnailDialog", u"\uff0b", None))
        self.buttonLayerUp.setText(QCoreApplication.translate("ThumbnailDialog", u"\u4e0a\u3078", None))
        self.buttonLayerDown.setText(QCoreApplication.translate("ThumbnailDialog", u"\u4e0b\u3078", None))
        self.buttonRemoveLayer.setText(QCoreApplication.translate("ThumbnailDialog", u"\u524a\u9664", None))
        self.labelHelp.setText(QCoreApplication.translate("ThumbnailDialog", u"Ctrl\uff0b\u30db\u30a4\u30fc\u30eb\uff1a\u8868\u793a\u500d\u7387\u3000Space\uff0b\u30c9\u30e9\u30c3\u30b0\uff1a\u8868\u793a\u4f4d\u7f6e", None))
        self.buttonGuideThumbnail.setText(QCoreApplication.translate("ThumbnailDialog", u"\u30ac\u30a4\u30c9", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideThumbnail.setToolTip(QCoreApplication.translate("ThumbnailDialog", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.labelViewZoom.setText(QCoreApplication.translate("ThumbnailDialog", u"\u8868\u793a\u500d\u7387", None))
        self.buttonZoomOut.setText(QCoreApplication.translate("ThumbnailDialog", u"\u2212", None))
        self.spinViewZoom.setSuffix(QCoreApplication.translate("ThumbnailDialog", u" %", None))
        self.buttonZoomIn.setText(QCoreApplication.translate("ThumbnailDialog", u"\uff0b", None))
        self.buttonFit.setText(QCoreApplication.translate("ThumbnailDialog", u"\u5168\u4f53\u8868\u793a", None))
        self.buttonCancel.setText(QCoreApplication.translate("ThumbnailDialog", u"\u30ad\u30e3\u30f3\u30bb\u30eb", None))
        self.buttonApply.setText(QCoreApplication.translate("ThumbnailDialog", u"\u9069\u7528", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_ThumbnailDialog
