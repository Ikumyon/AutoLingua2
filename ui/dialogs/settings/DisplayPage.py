# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'DisplayPage.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QFormLayout,
    QHBoxLayout, QLabel, QListView, QListWidget,
    QListWidgetItem, QSizePolicy, QSlider, QSpinBox,
    QWidget)

class Ui_SettingsDisplayPage(object):
    def setupUi(self, SettingsDisplayPage):
        if not SettingsDisplayPage.objectName():
            SettingsDisplayPage.setObjectName(u"SettingsDisplayPage")
        self.formDisplay = QFormLayout(SettingsDisplayPage)
        self.formDisplay.setObjectName(u"formDisplay")
        self.labelTheme = QLabel(SettingsDisplayPage)
        self.labelTheme.setObjectName(u"labelTheme")

        self.formDisplay.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelTheme)

        self.listThemes = QListWidget(SettingsDisplayPage)
        self.listThemes.setObjectName(u"listThemes")
        self.listThemes.setViewMode(QListView.ViewMode.IconMode)
        self.listThemes.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.listThemes.setIconSize(QSize(64, 64))
        self.listThemes.setMovement(QListView.Movement.Static)
        self.listThemes.setFlow(QListView.Flow.LeftToRight)
        self.listThemes.setSpacing(10)
        self.listThemes.setWrapping(True)
        self.listThemes.setResizeMode(QListView.ResizeMode.Adjust)
        self.listThemes.setWordWrap(True)
        self.listThemes.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.listThemes.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

        self.formDisplay.setWidget(0, QFormLayout.ItemRole.FieldRole, self.listThemes)

        self.labelIconTheme = QLabel(SettingsDisplayPage)
        self.labelIconTheme.setObjectName(u"labelIconTheme")

        self.formDisplay.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelIconTheme)

        self.listIconThemes = QListWidget(SettingsDisplayPage)
        self.listIconThemes.setObjectName(u"listIconThemes")
        self.listIconThemes.setViewMode(QListView.ViewMode.IconMode)
        self.listIconThemes.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.listIconThemes.setIconSize(QSize(64, 64))
        self.listIconThemes.setMovement(QListView.Movement.Static)
        self.listIconThemes.setFlow(QListView.Flow.LeftToRight)
        self.listIconThemes.setSpacing(10)
        self.listIconThemes.setWrapping(True)
        self.listIconThemes.setResizeMode(QListView.ResizeMode.Adjust)
        self.listIconThemes.setWordWrap(True)
        self.listIconThemes.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.listIconThemes.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

        self.formDisplay.setWidget(1, QFormLayout.ItemRole.FieldRole, self.listIconThemes)

        self.labelAppearanceIconSize = QLabel(SettingsDisplayPage)
        self.labelAppearanceIconSize.setObjectName(u"labelAppearanceIconSize")

        self.formDisplay.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelAppearanceIconSize)

        self.layoutAppearanceIconSize = QHBoxLayout()
        self.layoutAppearanceIconSize.setObjectName(u"layoutAppearanceIconSize")
        self.sliderAppearanceIconSize = QSlider(SettingsDisplayPage)
        self.sliderAppearanceIconSize.setObjectName(u"sliderAppearanceIconSize")
        self.sliderAppearanceIconSize.setMinimum(32)
        self.sliderAppearanceIconSize.setMaximum(192)
        self.sliderAppearanceIconSize.setValue(64)
        self.sliderAppearanceIconSize.setOrientation(Qt.Orientation.Horizontal)

        self.layoutAppearanceIconSize.addWidget(self.sliderAppearanceIconSize)

        self.spinAppearanceIconSize = QSpinBox(SettingsDisplayPage)
        self.spinAppearanceIconSize.setObjectName(u"spinAppearanceIconSize")
        self.spinAppearanceIconSize.setMinimum(32)
        self.spinAppearanceIconSize.setMaximum(192)
        self.spinAppearanceIconSize.setValue(64)

        self.layoutAppearanceIconSize.addWidget(self.spinAppearanceIconSize)


        self.formDisplay.setLayout(2, QFormLayout.ItemRole.FieldRole, self.layoutAppearanceIconSize)

        self.labelFontSize = QLabel(SettingsDisplayPage)
        self.labelFontSize.setObjectName(u"labelFontSize")

        self.formDisplay.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelFontSize)

        self.spinFontSize = QSpinBox(SettingsDisplayPage)
        self.spinFontSize.setObjectName(u"spinFontSize")
        self.spinFontSize.setMinimum(8)
        self.spinFontSize.setMaximum(32)
        self.spinFontSize.setValue(11)

        self.formDisplay.setWidget(3, QFormLayout.ItemRole.FieldRole, self.spinFontSize)

        self.checkWrapTable = QCheckBox(SettingsDisplayPage)
        self.checkWrapTable.setObjectName(u"checkWrapTable")
        self.checkWrapTable.setChecked(True)

        self.formDisplay.setWidget(4, QFormLayout.ItemRole.FieldRole, self.checkWrapTable)

#if QT_CONFIG(shortcut)
        self.labelAppearanceIconSize.setBuddy(self.spinAppearanceIconSize)
#endif // QT_CONFIG(shortcut)

        self.retranslateUi(SettingsDisplayPage)

        QMetaObject.connectSlotsByName(SettingsDisplayPage)
    # setupUi

    def retranslateUi(self, SettingsDisplayPage):
        self.labelTheme.setText(QCoreApplication.translate("SettingsDisplayPage", u"\u30c6\u30fc\u30de", None))
        self.labelIconTheme.setText(QCoreApplication.translate("SettingsDisplayPage", u"\u30a2\u30a4\u30b3\u30f3\u30bb\u30c3\u30c8", None))
        self.labelAppearanceIconSize.setText(QCoreApplication.translate("SettingsDisplayPage", u"\u30a2\u30a4\u30b3\u30f3\u30b5\u30a4\u30ba", None))
        self.spinAppearanceIconSize.setSuffix(QCoreApplication.translate("SettingsDisplayPage", u" px", None))
        self.labelFontSize.setText(QCoreApplication.translate("SettingsDisplayPage", u"\u6587\u5b57\u30b5\u30a4\u30ba", None))
        self.checkWrapTable.setText(QCoreApplication.translate("SettingsDisplayPage", u"\u4e00\u89a7\u3067\u6587\u7ae0\u3092\u6298\u308a\u8fd4\u3059", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SettingsDisplayPage
