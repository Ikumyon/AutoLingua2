# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'InitialSetupDialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QLabel,
    QPushButton, QScrollArea, QSizePolicy, QSpacerItem,
    QStackedWidget, QVBoxLayout, QWidget)

class Ui_InitialSetupDialog(object):
    def setupUi(self, InitialSetupDialog):
        if not InitialSetupDialog.objectName():
            InitialSetupDialog.setObjectName(u"InitialSetupDialog")
        InitialSetupDialog.setMinimumSize(QSize(620, 480))
        self.layoutWizard = QVBoxLayout(InitialSetupDialog)
        self.layoutWizard.setObjectName(u"layoutWizard")
        self.labelSteps = QLabel(InitialSetupDialog)
        self.labelSteps.setObjectName(u"labelSteps")

        self.layoutWizard.addWidget(self.labelSteps)

        self.stackPages = QStackedWidget(InitialSetupDialog)
        self.stackPages.setObjectName(u"stackPages")
        self.pageChooseAi = QWidget()
        self.pageChooseAi.setObjectName(u"pageChooseAi")
        self.layoutChoose = QVBoxLayout(self.pageChooseAi)
        self.layoutChoose.setObjectName(u"layoutChoose")
        self.labelChoose = QLabel(self.pageChooseAi)
        self.labelChoose.setObjectName(u"labelChoose")

        self.layoutChoose.addWidget(self.labelChoose)

        self.labelLater = QLabel(self.pageChooseAi)
        self.labelLater.setObjectName(u"labelLater")

        self.layoutChoose.addWidget(self.labelLater)

        self.scrollOptions = QScrollArea(self.pageChooseAi)
        self.scrollOptions.setObjectName(u"scrollOptions")
        self.scrollOptions.setWidgetResizable(True)
        self.optionsContainer = QWidget()
        self.optionsContainer.setObjectName(u"optionsContainer")
        self.layoutOptions = QVBoxLayout(self.optionsContainer)
        self.layoutOptions.setObjectName(u"layoutOptions")
        self.labelNoOptions = QLabel(self.optionsContainer)
        self.labelNoOptions.setObjectName(u"labelNoOptions")
        self.labelNoOptions.setWordWrap(True)

        self.layoutOptions.addWidget(self.labelNoOptions)

        self.scrollOptions.setWidget(self.optionsContainer)

        self.layoutChoose.addWidget(self.scrollOptions)

        self.stackPages.addWidget(self.pageChooseAi)
        self.pageConfigureAi = QWidget()
        self.pageConfigureAi.setObjectName(u"pageConfigureAi")
        self.layoutConfigure = QVBoxLayout(self.pageConfigureAi)
        self.layoutConfigure.setObjectName(u"layoutConfigure")
        self.labelProviderTitle = QLabel(self.pageConfigureAi)
        self.labelProviderTitle.setObjectName(u"labelProviderTitle")

        self.layoutConfigure.addWidget(self.labelProviderTitle)

        self.setupContainer = QWidget(self.pageConfigureAi)
        self.setupContainer.setObjectName(u"setupContainer")
        self.layoutSetupPanel = QVBoxLayout(self.setupContainer)
        self.layoutSetupPanel.setObjectName(u"layoutSetupPanel")
        self.layoutSetupPanel.setContentsMargins(0, 0, 0, 0)

        self.layoutConfigure.addWidget(self.setupContainer)

        self.stackPages.addWidget(self.pageConfigureAi)

        self.layoutWizard.addWidget(self.stackPages)

        self.labelError = QLabel(InitialSetupDialog)
        self.labelError.setObjectName(u"labelError")
        self.labelError.setWordWrap(True)

        self.layoutWizard.addWidget(self.labelError)

        self.layoutNavigation = QHBoxLayout()
        self.layoutNavigation.setObjectName(u"layoutNavigation")
        self.buttonGuideSetup = QPushButton(InitialSetupDialog)
        self.buttonGuideSetup.setObjectName(u"buttonGuideSetup")
        self.buttonGuideSetup.setAutoDefault(False)

        self.layoutNavigation.addWidget(self.buttonGuideSetup)

        self.buttonBack = QPushButton(InitialSetupDialog)
        self.buttonBack.setObjectName(u"buttonBack")
        self.buttonBack.setAutoDefault(False)

        self.layoutNavigation.addWidget(self.buttonBack)

        self.buttonSkip = QPushButton(InitialSetupDialog)
        self.buttonSkip.setObjectName(u"buttonSkip")
        self.buttonSkip.setAutoDefault(False)

        self.layoutNavigation.addWidget(self.buttonSkip)

        self.navigationSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutNavigation.addItem(self.navigationSpacer)

        self.buttonNext = QPushButton(InitialSetupDialog)
        self.buttonNext.setObjectName(u"buttonNext")
        self.buttonNext.setAutoDefault(False)

        self.layoutNavigation.addWidget(self.buttonNext)

        self.buttonFinish = QPushButton(InitialSetupDialog)
        self.buttonFinish.setObjectName(u"buttonFinish")
        self.buttonFinish.setAutoDefault(False)

        self.layoutNavigation.addWidget(self.buttonFinish)


        self.layoutWizard.addLayout(self.layoutNavigation)


        self.retranslateUi(InitialSetupDialog)

        QMetaObject.connectSlotsByName(InitialSetupDialog)
    # setupUi

    def retranslateUi(self, InitialSetupDialog):
        InitialSetupDialog.setWindowTitle(QCoreApplication.translate("InitialSetupDialog", u"\u521d\u671f\u8a2d\u5b9a", None))
        self.labelSteps.setText("")
#if QT_CONFIG(accessibility)
        self.pageChooseAi.setAccessibleName(QCoreApplication.translate("InitialSetupDialog", u"AI\u3092\u9078\u3076", None))
#endif // QT_CONFIG(accessibility)
        self.labelChoose.setText(QCoreApplication.translate("InitialSetupDialog", u"\u5229\u7528\u3059\u308bAI\u3092\u9078\u3093\u3067\u304f\u3060\u3055\u3044", None))
        self.labelLater.setText(QCoreApplication.translate("InitialSetupDialog", u"\u8a2d\u5b9a\u306f\u3042\u3068\u304b\u3089\u5909\u66f4\u3067\u304d\u307e\u3059\u3002", None))
        self.labelNoOptions.setText(QCoreApplication.translate("InitialSetupDialog", u"\u5229\u7528\u3067\u304d\u308bAI\u304c\u767b\u9332\u3055\u308c\u3066\u3044\u307e\u305b\u3093\u3002", None))
#if QT_CONFIG(accessibility)
        self.pageConfigureAi.setAccessibleName(QCoreApplication.translate("InitialSetupDialog", u"\u8a2d\u5b9a\u3059\u308b", None))
#endif // QT_CONFIG(accessibility)
        self.labelProviderTitle.setText("")
        self.labelError.setText("")
        self.buttonGuideSetup.setText(QCoreApplication.translate("InitialSetupDialog", u"\u8a2d\u5b9a\u624b\u9806", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideSetup.setToolTip(QCoreApplication.translate("InitialSetupDialog", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.buttonBack.setText(QCoreApplication.translate("InitialSetupDialog", u"\u623b\u308b", None))
        self.buttonSkip.setText(QCoreApplication.translate("InitialSetupDialog", u"\u3042\u3068\u3067\u8a2d\u5b9a\u3059\u308b", None))
        self.buttonNext.setText(QCoreApplication.translate("InitialSetupDialog", u"\u6b21\u3078", None))
        self.buttonFinish.setText(QCoreApplication.translate("InitialSetupDialog", u"\u5b8c\u4e86", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_InitialSetupDialog
