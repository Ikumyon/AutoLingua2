# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GlossaryTermDialog.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QCheckBox, QComboBox,
    QDialog, QDialogButtonBox, QFormLayout, QHBoxLayout,
    QLabel, QLineEdit, QListWidget, QListWidgetItem,
    QPlainTextEdit, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_GlossaryTermDialog(object):
    def setupUi(self, GlossaryTermDialog):
        if not GlossaryTermDialog.objectName():
            GlossaryTermDialog.setObjectName(u"GlossaryTermDialog")
        GlossaryTermDialog.resize(680, 540)
        self.layoutRoot = QVBoxLayout(GlossaryTermDialog)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.labelTermScope = QLabel(GlossaryTermDialog)
        self.labelTermScope.setObjectName(u"labelTermScope")
        self.labelTermScope.setWordWrap(True)

        self.layoutRoot.addWidget(self.labelTermScope)

        self.formTerm = QFormLayout()
        self.formTerm.setObjectName(u"formTerm")
        self.labelPart = QLabel(GlossaryTermDialog)
        self.labelPart.setObjectName(u"labelPart")

        self.formTerm.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelPart)

        self.comboTermPart = QComboBox(GlossaryTermDialog)
        self.comboTermPart.setObjectName(u"comboTermPart")

        self.formTerm.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboTermPart)

        self.labelSource = QLabel(GlossaryTermDialog)
        self.labelSource.setObjectName(u"labelSource")

        self.formTerm.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelSource)

        self.editTermSource = QLineEdit(GlossaryTermDialog)
        self.editTermSource.setObjectName(u"editTermSource")

        self.formTerm.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editTermSource)

        self.labelTranslation = QLabel(GlossaryTermDialog)
        self.labelTranslation.setObjectName(u"labelTranslation")

        self.formTerm.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelTranslation)

        self.editTermTranslation = QLineEdit(GlossaryTermDialog)
        self.editTermTranslation.setObjectName(u"editTermTranslation")

        self.formTerm.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editTermTranslation)

        self.labelVariants = QLabel(GlossaryTermDialog)
        self.labelVariants.setObjectName(u"labelVariants")

        self.formTerm.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelVariants)

        self.layoutVariantInput = QHBoxLayout()
        self.layoutVariantInput.setObjectName(u"layoutVariantInput")
        self.editTermVariant = QLineEdit(GlossaryTermDialog)
        self.editTermVariant.setObjectName(u"editTermVariant")

        self.layoutVariantInput.addWidget(self.editTermVariant)

        self.buttonAddVariant = QPushButton(GlossaryTermDialog)
        self.buttonAddVariant.setObjectName(u"buttonAddVariant")

        self.layoutVariantInput.addWidget(self.buttonAddVariant)


        self.formTerm.setLayout(3, QFormLayout.ItemRole.FieldRole, self.layoutVariantInput)


        self.layoutRoot.addLayout(self.formTerm)

        self.listTermVariants = QListWidget(GlossaryTermDialog)
        self.listTermVariants.setObjectName(u"listTermVariants")
        self.listTermVariants.setMaximumHeight(120)

        self.layoutRoot.addWidget(self.listTermVariants)

        self.buttonRemoveVariant = QPushButton(GlossaryTermDialog)
        self.buttonRemoveVariant.setObjectName(u"buttonRemoveVariant")

        self.layoutRoot.addWidget(self.buttonRemoveVariant)

        self.labelTargetVariants = QLabel(GlossaryTermDialog)
        self.labelTargetVariants.setObjectName(u"labelTargetVariants")

        self.layoutRoot.addWidget(self.labelTargetVariants)

        self.layoutTargetVariantInput = QHBoxLayout()
        self.layoutTargetVariantInput.setObjectName(u"layoutTargetVariantInput")
        self.editTargetVariant = QLineEdit(GlossaryTermDialog)
        self.editTargetVariant.setObjectName(u"editTargetVariant")

        self.layoutTargetVariantInput.addWidget(self.editTargetVariant)

        self.buttonAddTargetVariant = QPushButton(GlossaryTermDialog)
        self.buttonAddTargetVariant.setObjectName(u"buttonAddTargetVariant")

        self.layoutTargetVariantInput.addWidget(self.buttonAddTargetVariant)


        self.layoutRoot.addLayout(self.layoutTargetVariantInput)

        self.listTargetVariants = QListWidget(GlossaryTermDialog)
        self.listTargetVariants.setObjectName(u"listTargetVariants")
        self.listTargetVariants.setMaximumHeight(120)

        self.layoutRoot.addWidget(self.listTargetVariants)

        self.buttonRemoveTargetVariant = QPushButton(GlossaryTermDialog)
        self.buttonRemoveTargetVariant.setObjectName(u"buttonRemoveTargetVariant")

        self.layoutRoot.addWidget(self.buttonRemoveTargetVariant)

        self.checkTargetCaseSensitive = QCheckBox(GlossaryTermDialog)
        self.checkTargetCaseSensitive.setObjectName(u"checkTargetCaseSensitive")

        self.layoutRoot.addWidget(self.checkTargetCaseSensitive)

        self.labelMemo = QLabel(GlossaryTermDialog)
        self.labelMemo.setObjectName(u"labelMemo")

        self.layoutRoot.addWidget(self.labelMemo)

        self.editTermMemo = QPlainTextEdit(GlossaryTermDialog)
        self.editTermMemo.setObjectName(u"editTermMemo")

        self.layoutRoot.addWidget(self.editTermMemo)

        self.checkTermCaseSensitive = QCheckBox(GlossaryTermDialog)
        self.checkTermCaseSensitive.setObjectName(u"checkTermCaseSensitive")

        self.layoutRoot.addWidget(self.checkTermCaseSensitive)

        self.buttonBox = QDialogButtonBox(GlossaryTermDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Save)

        self.layoutRoot.addWidget(self.buttonBox)


        self.retranslateUi(GlossaryTermDialog)

        QMetaObject.connectSlotsByName(GlossaryTermDialog)
    # setupUi

    def retranslateUi(self, GlossaryTermDialog):
        GlossaryTermDialog.setWindowTitle(QCoreApplication.translate("GlossaryTermDialog", u"\u7528\u8a9e\u3092\u8ffd\u52a0\uff0f\u7de8\u96c6", None))
        self.labelTermScope.setText("")
        self.labelPart.setText(QCoreApplication.translate("GlossaryTermDialog", u"\u54c1\u8a5e", None))
        self.labelSource.setText(QCoreApplication.translate("GlossaryTermDialog", u"\u539f\u8a9e", None))
        self.labelTranslation.setText(QCoreApplication.translate("GlossaryTermDialog", u"\u6307\u5b9a\u8a33", None))
        self.labelVariants.setText(QCoreApplication.translate("GlossaryTermDialog", u"\u539f\u6587\u306e\u4ed6\u5f62\u614b", None))
        self.editTermVariant.setPlaceholderText(QCoreApplication.translate("GlossaryTermDialog", u"Enter\u3067\u8ffd\u52a0", None))
        self.buttonAddVariant.setText(QCoreApplication.translate("GlossaryTermDialog", u"\uff0b", None))
        self.buttonRemoveVariant.setText(QCoreApplication.translate("GlossaryTermDialog", u"\u9078\u629e\u3057\u305f\u4ed6\u5f62\u614b\u3092\u524a\u9664", None))
        self.labelTargetVariants.setText(QCoreApplication.translate("GlossaryTermDialog", u"\u8a33\u306e\u4ed6\u5f62\u614b", None))
        self.editTargetVariant.setPlaceholderText(QCoreApplication.translate("GlossaryTermDialog", u"Enter\u3067\u8ffd\u52a0", None))
        self.buttonAddTargetVariant.setText(QCoreApplication.translate("GlossaryTermDialog", u"\uff0b", None))
        self.buttonRemoveTargetVariant.setText(QCoreApplication.translate("GlossaryTermDialog", u"\u9078\u629e\u3057\u305f\u8a33\u306e\u4ed6\u5f62\u614b\u3092\u524a\u9664", None))
        self.checkTargetCaseSensitive.setText(QCoreApplication.translate("GlossaryTermDialog", u"\u8a33\u306e\u5927\u6587\u5b57\u30fb\u5c0f\u6587\u5b57\u3092\u533a\u5225\u3059\u308b", None))
        self.labelMemo.setText(QCoreApplication.translate("GlossaryTermDialog", u"\u30e1\u30e2", None))
        self.editTermMemo.setPlaceholderText(QCoreApplication.translate("GlossaryTermDialog", u"\u6ce8\u610f\u70b9\u30fb\u78ba\u8a8d\u4e8b\u9805\u306a\u3069", None))
        self.checkTermCaseSensitive.setText(QCoreApplication.translate("GlossaryTermDialog", u"\u539f\u6587\u306e\u5927\u6587\u5b57\u30fb\u5c0f\u6587\u5b57\u3092\u533a\u5225\u3059\u308b", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_GlossaryTermDialog
