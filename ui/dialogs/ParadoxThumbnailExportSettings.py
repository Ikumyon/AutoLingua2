# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ParadoxThumbnailExportSettings.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFormLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QWidget)

class Ui_ParadoxThumbnailExportSettings(object):
    def setupUi(self, ParadoxThumbnailExportSettings):
        if not ParadoxThumbnailExportSettings.objectName():
            ParadoxThumbnailExportSettings.setObjectName(u"ParadoxThumbnailExportSettings")
        self.layoutDescriptor = QFormLayout(ParadoxThumbnailExportSettings)
        self.layoutDescriptor.setObjectName(u"layoutDescriptor")
        self.checkUpdatePicture = QCheckBox(ParadoxThumbnailExportSettings)
        self.checkUpdatePicture.setObjectName(u"checkUpdatePicture")
        self.checkUpdatePicture.setChecked(True)

        self.layoutDescriptor.setWidget(0, QFormLayout.ItemRole.SpanningRole, self.checkUpdatePicture)

        self.layoutDescriptorLabel1 = QLabel(ParadoxThumbnailExportSettings)
        self.layoutDescriptorLabel1.setObjectName(u"layoutDescriptorLabel1")

        self.layoutDescriptor.setWidget(1, QFormLayout.ItemRole.LabelRole, self.layoutDescriptorLabel1)

        self.layoutDescriptorPath = QHBoxLayout()
        self.layoutDescriptorPath.setObjectName(u"layoutDescriptorPath")
        self.editDescriptorPath = QLineEdit(ParadoxThumbnailExportSettings)
        self.editDescriptorPath.setObjectName(u"editDescriptorPath")

        self.layoutDescriptorPath.addWidget(self.editDescriptorPath)

        self.buttonBrowseDescriptor = QPushButton(ParadoxThumbnailExportSettings)
        self.buttonBrowseDescriptor.setObjectName(u"buttonBrowseDescriptor")

        self.layoutDescriptorPath.addWidget(self.buttonBrowseDescriptor)


        self.layoutDescriptor.setLayout(1, QFormLayout.ItemRole.FieldRole, self.layoutDescriptorPath)


        self.retranslateUi(ParadoxThumbnailExportSettings)

        QMetaObject.connectSlotsByName(ParadoxThumbnailExportSettings)
    # setupUi

    def retranslateUi(self, ParadoxThumbnailExportSettings):
        self.checkUpdatePicture.setText(QCoreApplication.translate("ParadoxThumbnailExportSettings", u".mod\u306e\u753b\u50cf\u6307\u5b9a\u3092\u66f4\u65b0", None))
        self.layoutDescriptorLabel1.setText(QCoreApplication.translate("ParadoxThumbnailExportSettings", u".mod\u30d5\u30a1\u30a4\u30eb", None))
        self.editDescriptorPath.setText(QCoreApplication.translate("ParadoxThumbnailExportSettings", u"descriptor.mod", None))
        self.buttonBrowseDescriptor.setText(QCoreApplication.translate("ParadoxThumbnailExportSettings", u"\u53c2\u7167\u2026", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_ParadoxThumbnailExportSettings
