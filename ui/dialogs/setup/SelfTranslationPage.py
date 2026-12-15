# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SelfTranslationPage.ui'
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
    QLabel, QLineEdit, QProgressBar, QPushButton,
    QRadioButton, QSizePolicy, QSpacerItem, QStackedWidget,
    QVBoxLayout, QWidget)

class Ui_SetupSelfTranslationPage(object):
    def setupUi(self, SetupSelfTranslationPage):
        if not SetupSelfTranslationPage.objectName():
            SetupSelfTranslationPage.setObjectName(u"SetupSelfTranslationPage")
        self.layoutSelfTranslation = QVBoxLayout(SetupSelfTranslationPage)
        self.layoutSelfTranslation.setObjectName(u"layoutSelfTranslation")
        self.layoutSelfTranslation.setContentsMargins(0, 0, 0, 0)
        self.labelTitle = QLabel(SetupSelfTranslationPage)
        self.labelTitle.setObjectName(u"labelTitle")

        self.layoutSelfTranslation.addWidget(self.labelTitle)

        self.optionsContainer = QWidget(SetupSelfTranslationPage)
        self.optionsContainer.setObjectName(u"optionsContainer")
        self.layoutOptions = QVBoxLayout(self.optionsContainer)
        self.layoutOptions.setObjectName(u"layoutOptions")
        self.layoutOptions.setContentsMargins(0, 0, 0, 0)
        self.formTarget = QFormLayout()
        self.formTarget.setObjectName(u"formTarget")
        self.labelLanguage = QLabel(self.optionsContainer)
        self.labelLanguage.setObjectName(u"labelLanguage")

        self.formTarget.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelLanguage)

        self.comboTargetLanguage = QComboBox(self.optionsContainer)
        self.comboTargetLanguage.setObjectName(u"comboTargetLanguage")
        self.comboTargetLanguage.setEditable(True)
        self.comboTargetLanguage.setInsertPolicy(QComboBox.NoInsert)

        self.formTarget.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboTargetLanguage)

        self.buttonCustomLanguage = QPushButton(self.optionsContainer)
        self.buttonCustomLanguage.setObjectName(u"buttonCustomLanguage")
        self.buttonCustomLanguage.setCheckable(True)
        self.buttonCustomLanguage.setAutoDefault(False)

        self.formTarget.setWidget(1, QFormLayout.ItemRole.FieldRole, self.buttonCustomLanguage)

        self.customLanguageContainer = QWidget(self.optionsContainer)
        self.customLanguageContainer.setObjectName(u"customLanguageContainer")
        self.formCustomLanguage = QFormLayout(self.customLanguageContainer)
        self.formCustomLanguage.setObjectName(u"formCustomLanguage")
        self.formCustomLanguage.setContentsMargins(0, 0, 0, 0)
        self.labelCustomTag = QLabel(self.customLanguageContainer)
        self.labelCustomTag.setObjectName(u"labelCustomTag")

        self.formCustomLanguage.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelCustomTag)

        self.editLanguageTag = QLineEdit(self.customLanguageContainer)
        self.editLanguageTag.setObjectName(u"editLanguageTag")

        self.formCustomLanguage.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editLanguageTag)

        self.labelCustomName = QLabel(self.customLanguageContainer)
        self.labelCustomName.setObjectName(u"labelCustomName")

        self.formCustomLanguage.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelCustomName)

        self.editLanguageName = QLineEdit(self.customLanguageContainer)
        self.editLanguageName.setObjectName(u"editLanguageName")

        self.formCustomLanguage.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editLanguageName)


        self.formTarget.setWidget(2, QFormLayout.ItemRole.SpanningRole, self.customLanguageContainer)


        self.layoutOptions.addLayout(self.formTarget)

        self.radioAi = QRadioButton(self.optionsContainer)
        self.radioAi.setObjectName(u"radioAi")
        self.radioAi.setChecked(True)

        self.layoutOptions.addWidget(self.radioAi)

        self.radioExport = QRadioButton(self.optionsContainer)
        self.radioExport.setObjectName(u"radioExport")

        self.layoutOptions.addWidget(self.radioExport)

        self.stackMethod = QStackedWidget(self.optionsContainer)
        self.stackMethod.setObjectName(u"stackMethod")
        self.pageAi = QWidget()
        self.pageAi.setObjectName(u"pageAi")
        self.layoutAi = QVBoxLayout(self.pageAi)
        self.layoutAi.setObjectName(u"layoutAi")
        self.formAi = QFormLayout()
        self.formAi.setObjectName(u"formAi")
        self.labelProvider = QLabel(self.pageAi)
        self.labelProvider.setObjectName(u"labelProvider")

        self.formAi.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelProvider)

        self.comboProvider = QComboBox(self.pageAi)
        self.comboProvider.setObjectName(u"comboProvider")

        self.formAi.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboProvider)

        self.labelModel = QLabel(self.pageAi)
        self.labelModel.setObjectName(u"labelModel")

        self.formAi.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelModel)

        self.comboModel = QComboBox(self.pageAi)
        self.comboModel.setObjectName(u"comboModel")

        self.formAi.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboModel)


        self.layoutAi.addLayout(self.formAi)

        self.labelAiDescription = QLabel(self.pageAi)
        self.labelAiDescription.setObjectName(u"labelAiDescription")
        self.labelAiDescription.setWordWrap(True)

        self.layoutAi.addWidget(self.labelAiDescription)

        self.labelCoverage = QLabel(self.pageAi)
        self.labelCoverage.setObjectName(u"labelCoverage")

        self.layoutAi.addWidget(self.labelCoverage)

        self.stackMethod.addWidget(self.pageAi)
        self.pageExport = QWidget()
        self.pageExport.setObjectName(u"pageExport")
        self.layoutExport = QVBoxLayout(self.pageExport)
        self.layoutExport.setObjectName(u"layoutExport")
        self.labelExportDescription = QLabel(self.pageExport)
        self.labelExportDescription.setObjectName(u"labelExportDescription")
        self.labelExportDescription.setWordWrap(True)

        self.layoutExport.addWidget(self.labelExportDescription)

        self.labelManualSteps = QLabel(self.pageExport)
        self.labelManualSteps.setObjectName(u"labelManualSteps")
        self.labelManualSteps.setWordWrap(True)

        self.layoutExport.addWidget(self.labelManualSteps)

        self.stackMethod.addWidget(self.pageExport)

        self.layoutOptions.addWidget(self.stackMethod)


        self.layoutSelfTranslation.addWidget(self.optionsContainer)

        self.layoutActions = QHBoxLayout()
        self.layoutActions.setObjectName(u"layoutActions")
        self.actionSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutActions.addItem(self.actionSpacer)

        self.buttonExport = QPushButton(SetupSelfTranslationPage)
        self.buttonExport.setObjectName(u"buttonExport")
        self.buttonExport.setAutoDefault(False)

        self.layoutActions.addWidget(self.buttonExport)

        self.buttonTranslate = QPushButton(SetupSelfTranslationPage)
        self.buttonTranslate.setObjectName(u"buttonTranslate")
        self.buttonTranslate.setAutoDefault(False)

        self.layoutActions.addWidget(self.buttonTranslate)

        self.buttonStop = QPushButton(SetupSelfTranslationPage)
        self.buttonStop.setObjectName(u"buttonStop")
        self.buttonStop.setAutoDefault(False)

        self.layoutActions.addWidget(self.buttonStop)


        self.layoutSelfTranslation.addLayout(self.layoutActions)

        self.progressTranslation = QProgressBar(SetupSelfTranslationPage)
        self.progressTranslation.setObjectName(u"progressTranslation")
        self.progressTranslation.setValue(0)

        self.layoutSelfTranslation.addWidget(self.progressTranslation)

        self.labelStatus = QLabel(SetupSelfTranslationPage)
        self.labelStatus.setObjectName(u"labelStatus")
        self.labelStatus.setWordWrap(True)
        self.labelStatus.setTextFormat(Qt.PlainText)

        self.layoutSelfTranslation.addWidget(self.labelStatus)

        self.labelImmediateAction = QLabel(SetupSelfTranslationPage)
        self.labelImmediateAction.setObjectName(u"labelImmediateAction")
        self.labelImmediateAction.setWordWrap(True)

        self.layoutSelfTranslation.addWidget(self.labelImmediateAction)

        self.verticalSpacer = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutSelfTranslation.addItem(self.verticalSpacer)


        self.retranslateUi(SetupSelfTranslationPage)

        QMetaObject.connectSlotsByName(SetupSelfTranslationPage)
    # setupUi

    def retranslateUi(self, SetupSelfTranslationPage):
#if QT_CONFIG(accessibility)
        SetupSelfTranslationPage.setAccessibleName(QCoreApplication.translate("SetupSelfTranslationPage", u"\u30a2\u30d7\u30ea\u306e\u8868\u793a\u6587\u8a00\u306e\u7ffb\u8a33", None))
#endif // QT_CONFIG(accessibility)
        self.labelTitle.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u30a2\u30d7\u30ea\u306e\u8868\u793a\u6587\u8a00\u306e\u7ffb\u8a33", None))
        self.labelLanguage.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u7ffb\u8a33\u5148", None))
        self.comboTargetLanguage.setPlaceholderText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u73fe\u5730\u8a9e\u540d\u30fb\u8a00\u8a9e\u30b3\u30fc\u30c9\u3067\u691c\u7d22", None))
        self.buttonCustomLanguage.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u4e00\u89a7\u306b\u306a\u3044\u8a00\u8a9e\u3092\u6307\u5b9a", None))
        self.labelCustomTag.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u8a00\u8a9e\u30bf\u30b0", None))
        self.editLanguageTag.setPlaceholderText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u4f8b: ain / yue-HK", None))
        self.labelCustomName.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u8868\u793a\u540d", None))
        self.editLanguageName.setPlaceholderText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u8a00\u8a9e\u306e\u540d\u524d\u3092\u5165\u529b", None))
        self.radioAi.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"AI\u3067\u7ffb\u8a33\u3059\u308b", None))
        self.radioExport.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"TS\u3092\u66f8\u304d\u51fa\u3057\u3066\u81ea\u5206\u3067\u7ffb\u8a33\u3059\u308b", None))
        self.labelProvider.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u4f7f\u7528\u3059\u308bAI", None))
        self.labelModel.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u30e2\u30c7\u30eb", None))
        self.labelAiDescription.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u4e0d\u8db3\u3059\u308b\u6587\u8a00\u3092\u7ffb\u8a33\u3057\u3001\u8f9e\u66f8\u3092\u81ea\u52d5\u914d\u7f6e\u3057\u307e\u3059\u3002\u5b8c\u4e86\u5f8c\u3001\u8868\u793a\u8a00\u8a9e\u3092\u5207\u308a\u66ff\u3048\u307e\u3059\u3002AI\u3068\u30e2\u30c7\u30eb\u306f\u300c\u7ffb\u8a33 \u2192 AI\u300d\u3067\u8a2d\u5b9a\u3067\u304d\u307e\u3059\u3002", None))
        self.labelCoverage.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u672a\u7ffb\u8a33: \u2014", None))
        self.labelExportDescription.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u539f\u6587\u5165\u308a\u30fb\u8a33\u6587\u6b04\u304c\u672a\u7ffb\u8a33\u306eTS\u3092\u3001\u753b\u9762\u30fb\u6a5f\u80fd\u3054\u3068\u306b\u66f8\u304d\u51fa\u3057\u307e\u3059\u3002AI\u306e\u8a2d\u5b9a\u306f\u4e0d\u8981\u3067\u3059\u3002", None))
        self.labelManualSteps.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u7ffb\u8a33\u3001QM\u3078\u306e\u5909\u63db\u3001translations/<\u8a00\u8a9e\u30bf\u30b0>/ \u3078\u306e\u914d\u7f6e\u306f\u3054\u81ea\u8eab\u3067\u884c\u3063\u3066\u304f\u3060\u3055\u3044\u3002\u540c\u3058\u30d5\u30a9\u30eb\u30c0\u306b\u306f\u8a00\u8a9e\u3092\u767b\u9332\u3059\u308b metadata.json \u3082\u5fc5\u8981\u3067\u3059\u3002", None))
        self.buttonExport.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u4fdd\u5b58\u5148\u3092\u9078\u3093\u3067\u66f8\u304d\u51fa\u3059\u2026", None))
        self.buttonTranslate.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u7ffb\u8a33\u3092\u958b\u59cb", None))
        self.buttonStop.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u4e2d\u6b62", None))
        self.labelStatus.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u672a\u5b9f\u884c", None))
        self.labelImmediateAction.setText(QCoreApplication.translate("SetupSelfTranslationPage", u"\u7ffb\u8a33\u3068\u66f8\u304d\u51fa\u3057\u306f\u5404\u30dc\u30bf\u30f3\u3067\u5b9f\u884c\u3057\u307e\u3059\u3002\u8a2d\u5b9a\u306e\u300c\u30ad\u30e3\u30f3\u30bb\u30eb\u300d\u3067\u306f\u5b8c\u4e86\u6e08\u307f\u306e\u51e6\u7406\u306f\u53d6\u308a\u6d88\u3055\u308c\u307e\u305b\u3093\u3002", None))
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SetupSelfTranslationPage
