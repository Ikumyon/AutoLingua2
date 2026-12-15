# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AiSetupPage.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QScrollArea, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_AiSetupPage(object):
    def setupUi(self, AiSetupPage):
        if not AiSetupPage.objectName():
            AiSetupPage.setObjectName(u"AiSetupPage")
        self.layoutAiSetup = QVBoxLayout(AiSetupPage)
        self.layoutAiSetup.setObjectName(u"layoutAiSetup")
        self.authContainer = QWidget(AiSetupPage)
        self.authContainer.setObjectName(u"authContainer")
        self.layoutAuth = QVBoxLayout(self.authContainer)
        self.layoutAuth.setObjectName(u"layoutAuth")
        self.layoutAuth.setContentsMargins(0, 0, 0, 0)
        self.labelApiKey = QLabel(self.authContainer)
        self.labelApiKey.setObjectName(u"labelApiKey")

        self.layoutAuth.addWidget(self.labelApiKey)

        self.editApiKey = QLineEdit(self.authContainer)
        self.editApiKey.setObjectName(u"editApiKey")
        self.editApiKey.setEchoMode(QLineEdit.EchoMode.Password)

        self.layoutAuth.addWidget(self.editApiKey)


        self.layoutAiSetup.addWidget(self.authContainer)

        self.labelModel = QLabel(AiSetupPage)
        self.labelModel.setObjectName(u"labelModel")

        self.layoutAiSetup.addWidget(self.labelModel)

        self.scrollAreaModels = QScrollArea(AiSetupPage)
        self.scrollAreaModels.setObjectName(u"scrollAreaModels")
        self.scrollAreaModels.setWidgetResizable(True)
        self.scrollAreaModels.setMinimumSize(QSize(0, 140))
        self.modelContainer = QWidget()
        self.modelContainer.setObjectName(u"modelContainer")
        self.layoutModelList = QVBoxLayout(self.modelContainer)
        self.layoutModelList.setSpacing(4)
        self.layoutModelList.setObjectName(u"layoutModelList")
        self.scrollAreaModels.setWidget(self.modelContainer)

        self.layoutAiSetup.addWidget(self.scrollAreaModels)

        self.layoutModelActions = QHBoxLayout()
        self.layoutModelActions.setObjectName(u"layoutModelActions")
        self.buttonAddModel = QPushButton(AiSetupPage)
        self.buttonAddModel.setObjectName(u"buttonAddModel")
        self.buttonAddModel.setAutoDefault(False)

        self.layoutModelActions.addWidget(self.buttonAddModel)

        self.buttonResetModels = QPushButton(AiSetupPage)
        self.buttonResetModels.setObjectName(u"buttonResetModels")
        self.buttonResetModels.setAutoDefault(False)

        self.layoutModelActions.addWidget(self.buttonResetModels)


        self.layoutAiSetup.addLayout(self.layoutModelActions)

        self.buttonTestConnection = QPushButton(AiSetupPage)
        self.buttonTestConnection.setObjectName(u"buttonTestConnection")
        self.buttonTestConnection.setAutoDefault(False)

        self.layoutAiSetup.addWidget(self.buttonTestConnection)

        self.labelStatus = QLabel(AiSetupPage)
        self.labelStatus.setObjectName(u"labelStatus")
        self.labelStatus.setWordWrap(True)

        self.layoutAiSetup.addWidget(self.labelStatus)


        self.retranslateUi(AiSetupPage)

        QMetaObject.connectSlotsByName(AiSetupPage)
    # setupUi

    def retranslateUi(self, AiSetupPage):
        self.labelApiKey.setText(QCoreApplication.translate("AiSetupPage", u"API\u30ad\u30fc", None))
        self.labelModel.setText(QCoreApplication.translate("AiSetupPage", u"\u30e2\u30c7\u30eb", None))
        self.buttonAddModel.setText(QCoreApplication.translate("AiSetupPage", u"\uff0b \u30e2\u30c7\u30eb\u3092\u8ffd\u52a0", None))
        self.buttonResetModels.setText(QCoreApplication.translate("AiSetupPage", u"\u521d\u671f\u30e2\u30c7\u30eb\u306b\u30ea\u30bb\u30c3\u30c8", None))
        self.buttonTestConnection.setText(QCoreApplication.translate("AiSetupPage", u"\u63a5\u7d9a\u30c6\u30b9\u30c8", None))
        self.labelStatus.setText(QCoreApplication.translate("AiSetupPage", u"\u672a\u78ba\u8a8d", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_AiSetupPage
