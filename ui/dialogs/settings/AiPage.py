# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AiPage.ui'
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
    QLabel, QLineEdit, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_SettingsAiPage(object):
    def setupUi(self, SettingsAiPage):
        if not SettingsAiPage.objectName():
            SettingsAiPage.setObjectName(u"SettingsAiPage")
        SettingsAiPage.resize(680, 550)
        self.formAI = QFormLayout(SettingsAiPage)
        self.formAI.setObjectName(u"formAI")
        self.labelProvider = QLabel(SettingsAiPage)
        self.labelProvider.setObjectName(u"labelProvider")

        self.formAI.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelProvider)

        self.comboProvider = QComboBox(SettingsAiPage)
        self.comboProvider.addItem("")
        self.comboProvider.setObjectName(u"comboProvider")

        self.formAI.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboProvider)

        self.labelApiKey = QLabel(SettingsAiPage)
        self.labelApiKey.setObjectName(u"labelApiKey")

        self.formAI.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelApiKey)

        self.authContainer = QWidget(SettingsAiPage)
        self.authContainer.setObjectName(u"authContainer")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.authContainer.sizePolicy().hasHeightForWidth())
        self.authContainer.setSizePolicy(sizePolicy)
        self.layoutAuth = QVBoxLayout(self.authContainer)
        self.layoutAuth.setObjectName(u"layoutAuth")
        self.layoutAuth.setContentsMargins(0, 0, 0, 0)
        self.editApiKey = QLineEdit(self.authContainer)
        self.editApiKey.setObjectName(u"editApiKey")
        self.editApiKey.setEchoMode(QLineEdit.EchoMode.Password)

        self.layoutAuth.addWidget(self.editApiKey)


        self.formAI.setWidget(1, QFormLayout.ItemRole.FieldRole, self.authContainer)

        self.labelModel = QLabel(SettingsAiPage)
        self.labelModel.setObjectName(u"labelModel")

        self.formAI.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelModel)

        self.layoutModels = QVBoxLayout()
        self.layoutModels.setObjectName(u"layoutModels")
        self.scrollAreaModels = QScrollArea(SettingsAiPage)
        self.scrollAreaModels.setObjectName(u"scrollAreaModels")
        self.scrollAreaModels.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 400, 160))
        self.layoutModelList = QVBoxLayout(self.scrollAreaWidgetContents)
        self.layoutModelList.setSpacing(4)
        self.layoutModelList.setObjectName(u"layoutModelList")
        self.layoutModelList.setContentsMargins(4, 4, 4, 4)
        self.scrollAreaModels.setWidget(self.scrollAreaWidgetContents)

        self.layoutModels.addWidget(self.scrollAreaModels)

        self.layoutModelActions = QHBoxLayout()
        self.layoutModelActions.setObjectName(u"layoutModelActions")
        self.buttonAddModel = QPushButton(SettingsAiPage)
        self.buttonAddModel.setObjectName(u"buttonAddModel")

        self.layoutModelActions.addWidget(self.buttonAddModel)

        self.buttonResetModels = QPushButton(SettingsAiPage)
        self.buttonResetModels.setObjectName(u"buttonResetModels")

        self.layoutModelActions.addWidget(self.buttonResetModels)

        self.spacerModelActions = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutModelActions.addItem(self.spacerModelActions)


        self.layoutModels.addLayout(self.layoutModelActions)


        self.formAI.setLayout(2, QFormLayout.ItemRole.FieldRole, self.layoutModels)

        self.buttonTestConnection = QPushButton(SettingsAiPage)
        self.buttonTestConnection.setObjectName(u"buttonTestConnection")

        self.formAI.setWidget(3, QFormLayout.ItemRole.FieldRole, self.buttonTestConnection)

        self.labelProviderErrors = QLabel(SettingsAiPage)
        self.labelProviderErrors.setObjectName(u"labelProviderErrors")
        self.labelProviderErrors.setWordWrap(True)

        self.formAI.setWidget(4, QFormLayout.ItemRole.FieldRole, self.labelProviderErrors)


        self.retranslateUi(SettingsAiPage)

        QMetaObject.connectSlotsByName(SettingsAiPage)
    # setupUi

    def retranslateUi(self, SettingsAiPage):
        self.labelProvider.setText(QCoreApplication.translate("SettingsAiPage", u"\u30d7\u30ed\u30d0\u30a4\u30c0\u30fc", None))
        self.comboProvider.setItemText(0, QCoreApplication.translate("SettingsAiPage", u"OpenAI", None))

        self.labelApiKey.setText(QCoreApplication.translate("SettingsAiPage", u"API\u30ad\u30fc", None))
        self.labelModel.setText(QCoreApplication.translate("SettingsAiPage", u"\u30e2\u30c7\u30eb", None))
        self.buttonAddModel.setText(QCoreApplication.translate("SettingsAiPage", u"\uff0b \u30e2\u30c7\u30eb\u3092\u8ffd\u52a0", None))
        self.buttonResetModels.setText(QCoreApplication.translate("SettingsAiPage", u"\u521d\u671f\u30e2\u30c7\u30eb\u306b\u30ea\u30bb\u30c3\u30c8", None))
        self.buttonTestConnection.setText(QCoreApplication.translate("SettingsAiPage", u"\u63a5\u7d9a\u30c6\u30b9\u30c8", None))
        self.labelProviderErrors.setText("")
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SettingsAiPage
