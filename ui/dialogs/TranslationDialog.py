# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'TranslationDialog.ui'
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
    QDialog, QDialogButtonBox, QFormLayout, QGroupBox,
    QLabel, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_TranslationDialog(object):
    def setupUi(self, TranslationDialog):
        if not TranslationDialog.objectName():
            TranslationDialog.setObjectName(u"TranslationDialog")
        TranslationDialog.resize(520, 360)
        self.layoutRoot = QVBoxLayout(TranslationDialog)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.labelTitle = QLabel(TranslationDialog)
        self.labelTitle.setObjectName(u"labelTitle")
        self.labelTitle.setStyleSheet(u"font-size: 18px; font-weight: 600;")

        self.layoutRoot.addWidget(self.labelTitle)

        self.formLanguages = QFormLayout()
        self.formLanguages.setObjectName(u"formLanguages")
        self.labelSourceLanguage = QLabel(TranslationDialog)
        self.labelSourceLanguage.setObjectName(u"labelSourceLanguage")

        self.formLanguages.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelSourceLanguage)

        self.comboSourceLanguage = QComboBox(TranslationDialog)
        self.comboSourceLanguage.addItem("")
        self.comboSourceLanguage.setObjectName(u"comboSourceLanguage")

        self.formLanguages.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboSourceLanguage)

        self.labelTargetLanguage = QLabel(TranslationDialog)
        self.labelTargetLanguage.setObjectName(u"labelTargetLanguage")

        self.formLanguages.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelTargetLanguage)

        self.comboTargetLanguage = QComboBox(TranslationDialog)
        self.comboTargetLanguage.addItem("")
        self.comboTargetLanguage.setObjectName(u"comboTargetLanguage")

        self.formLanguages.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboTargetLanguage)


        self.layoutRoot.addLayout(self.formLanguages)

        self.groupTarget = QGroupBox(TranslationDialog)
        self.groupTarget.setObjectName(u"groupTarget")
        self.formTarget = QFormLayout(self.groupTarget)
        self.formTarget.setObjectName(u"formTarget")
        self.labelTotalText = QLabel(self.groupTarget)
        self.labelTotalText.setObjectName(u"labelTotalText")

        self.formTarget.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelTotalText)

        self.labelTotalValue = QLabel(self.groupTarget)
        self.labelTotalValue.setObjectName(u"labelTotalValue")

        self.formTarget.setWidget(0, QFormLayout.ItemRole.FieldRole, self.labelTotalValue)

        self.labelUntranslatedText = QLabel(self.groupTarget)
        self.labelUntranslatedText.setObjectName(u"labelUntranslatedText")

        self.formTarget.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelUntranslatedText)

        self.labelUntranslatedValue = QLabel(self.groupTarget)
        self.labelUntranslatedValue.setObjectName(u"labelUntranslatedValue")

        self.formTarget.setWidget(1, QFormLayout.ItemRole.FieldRole, self.labelUntranslatedValue)

        self.labelSelectedText = QLabel(self.groupTarget)
        self.labelSelectedText.setObjectName(u"labelSelectedText")

        self.formTarget.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelSelectedText)

        self.labelSelectedValue = QLabel(self.groupTarget)
        self.labelSelectedValue.setObjectName(u"labelSelectedValue")

        self.formTarget.setWidget(2, QFormLayout.ItemRole.FieldRole, self.labelSelectedValue)


        self.layoutRoot.addWidget(self.groupTarget)

        self.checkSkipTranslated = QCheckBox(TranslationDialog)
        self.checkSkipTranslated.setObjectName(u"checkSkipTranslated")
        self.checkSkipTranslated.setChecked(True)

        self.layoutRoot.addWidget(self.checkSkipTranslated)

        self.checkSkipLocked = QCheckBox(TranslationDialog)
        self.checkSkipLocked.setObjectName(u"checkSkipLocked")
        self.checkSkipLocked.setChecked(True)

        self.layoutRoot.addWidget(self.checkSkipLocked)

        self.spacerBottom = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutRoot.addItem(self.spacerBottom)

        self.buttonBox = QDialogButtonBox(TranslationDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)

        self.layoutRoot.addWidget(self.buttonBox)


        self.retranslateUi(TranslationDialog)
        self.buttonBox.accepted.connect(TranslationDialog.accept)
        self.buttonBox.rejected.connect(TranslationDialog.reject)

        QMetaObject.connectSlotsByName(TranslationDialog)
    # setupUi

    def retranslateUi(self, TranslationDialog):
        TranslationDialog.setWindowTitle(QCoreApplication.translate("TranslationDialog", u"\u7ffb\u8a33\u3092\u958b\u59cb", None))
        self.labelTitle.setText(QCoreApplication.translate("TranslationDialog", u"\u7ffb\u8a33\u8a2d\u5b9a", None))
        self.labelSourceLanguage.setText(QCoreApplication.translate("TranslationDialog", u"\u7ffb\u8a33\u5143", None))
        self.comboSourceLanguage.setItemText(0, QCoreApplication.translate("TranslationDialog", u"English", None))

        self.labelTargetLanguage.setText(QCoreApplication.translate("TranslationDialog", u"\u7ffb\u8a33\u5148", None))
        self.comboTargetLanguage.setItemText(0, QCoreApplication.translate("TranslationDialog", u"Japanese", None))

        self.groupTarget.setTitle(QCoreApplication.translate("TranslationDialog", u"\u5bfe\u8c61", None))
        self.labelTotalText.setText(QCoreApplication.translate("TranslationDialog", u"\u5168\u30ad\u30fc", None))
        self.labelTotalValue.setText(QCoreApplication.translate("TranslationDialog", u"0", None))
        self.labelUntranslatedText.setText(QCoreApplication.translate("TranslationDialog", u"\u672a\u7ffb\u8a33", None))
        self.labelUntranslatedValue.setText(QCoreApplication.translate("TranslationDialog", u"0", None))
        self.labelSelectedText.setText(QCoreApplication.translate("TranslationDialog", u"\u9078\u629e\u4e2d", None))
        self.labelSelectedValue.setText(QCoreApplication.translate("TranslationDialog", u"0", None))
        self.checkSkipTranslated.setText(QCoreApplication.translate("TranslationDialog", u"\u7ffb\u8a33\u6e08\u307f\u306e\u30ad\u30fc\u3092\u30b9\u30ad\u30c3\u30d7", None))
        self.checkSkipLocked.setText(QCoreApplication.translate("TranslationDialog", u"\u30ed\u30c3\u30af\u3055\u308c\u305f\u30ad\u30fc\u3092\u30b9\u30ad\u30c3\u30d7", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_TranslationDialog
