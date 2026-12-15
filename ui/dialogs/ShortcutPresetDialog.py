# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ShortcutPresetDialog.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDialog, QDialogButtonBox,
    QFormLayout, QLabel, QLineEdit, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_ShortcutPresetDialog(object):
    def setupUi(self, ShortcutPresetDialog):
        if not ShortcutPresetDialog.objectName():
            ShortcutPresetDialog.setObjectName(u"ShortcutPresetDialog")
        ShortcutPresetDialog.setMinimumSize(QSize(440, 0))
        self.layoutRoot = QVBoxLayout(ShortcutPresetDialog)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.formMetadata = QFormLayout()
        self.formMetadata.setObjectName(u"formMetadata")
        self.labelName = QLabel(ShortcutPresetDialog)
        self.labelName.setObjectName(u"labelName")

        self.formMetadata.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelName)

        self.editName = QLineEdit(ShortcutPresetDialog)
        self.editName.setObjectName(u"editName")

        self.formMetadata.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editName)

        self.labelDescription = QLabel(ShortcutPresetDialog)
        self.labelDescription.setObjectName(u"labelDescription")

        self.formMetadata.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelDescription)

        self.editDescription = QLineEdit(ShortcutPresetDialog)
        self.editDescription.setObjectName(u"editDescription")

        self.formMetadata.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editDescription)

        self.labelAuthor = QLabel(ShortcutPresetDialog)
        self.labelAuthor.setObjectName(u"labelAuthor")

        self.formMetadata.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelAuthor)

        self.editAuthor = QLineEdit(ShortcutPresetDialog)
        self.editAuthor.setObjectName(u"editAuthor")

        self.formMetadata.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editAuthor)

        self.labelTags = QLabel(ShortcutPresetDialog)
        self.labelTags.setObjectName(u"labelTags")

        self.formMetadata.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelTags)

        self.editTags = QLineEdit(ShortcutPresetDialog)
        self.editTags.setObjectName(u"editTags")

        self.formMetadata.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editTags)


        self.layoutRoot.addLayout(self.formMetadata)

        self.buttonBox = QDialogButtonBox(ShortcutPresetDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Save)

        self.layoutRoot.addWidget(self.buttonBox)


        self.retranslateUi(ShortcutPresetDialog)
        self.buttonBox.accepted.connect(ShortcutPresetDialog.accept)
        self.buttonBox.rejected.connect(ShortcutPresetDialog.reject)

        QMetaObject.connectSlotsByName(ShortcutPresetDialog)
    # setupUi

    def retranslateUi(self, ShortcutPresetDialog):
        ShortcutPresetDialog.setWindowTitle(QCoreApplication.translate("ShortcutPresetDialog", u"\u65b0\u898f\u30b7\u30e7\u30fc\u30c8\u30ab\u30c3\u30c8\u30bb\u30c3\u30c8", None))
        self.labelName.setText(QCoreApplication.translate("ShortcutPresetDialog", u"\u540d\u524d", None))
        self.labelDescription.setText(QCoreApplication.translate("ShortcutPresetDialog", u"\u8aac\u660e", None))
        self.labelAuthor.setText(QCoreApplication.translate("ShortcutPresetDialog", u"\u4f5c\u8005", None))
        self.editAuthor.setText(QCoreApplication.translate("ShortcutPresetDialog", u"User", None))
        self.labelTags.setText(QCoreApplication.translate("ShortcutPresetDialog", u"\u30bf\u30b0\uff08\u30ab\u30f3\u30de\u533a\u5207\u308a\uff09", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_ShortcutPresetDialog
