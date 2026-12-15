# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'TonePage.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QFrame,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QPlainTextEdit, QPushButton, QScrollArea, QSizePolicy,
    QSpacerItem, QSplitter, QStackedWidget, QTreeWidget,
    QTreeWidgetItem, QVBoxLayout, QWidget)

class Ui_SettingsTonePage(object):
    def setupUi(self, SettingsTonePage):
        if not SettingsTonePage.objectName():
            SettingsTonePage.setObjectName(u"SettingsTonePage")
        self.layoutRoot = QVBoxLayout(SettingsTonePage)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.layoutRoot.setContentsMargins(0, 0, 0, 0)
        self.formToneCommon = QFormLayout()
        self.formToneCommon.setObjectName(u"formToneCommon")
        self.labelToneSelection = QLabel(SettingsTonePage)
        self.labelToneSelection.setObjectName(u"labelToneSelection")

        self.formToneCommon.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelToneSelection)

        self.paneToneSelection = QWidget(SettingsTonePage)
        self.paneToneSelection.setObjectName(u"paneToneSelection")
        self.layoutToneSelection = QHBoxLayout(self.paneToneSelection)
        self.layoutToneSelection.setObjectName(u"layoutToneSelection")
        self.layoutToneSelection.setContentsMargins(0, 0, 0, 0)

        self.formToneCommon.setWidget(0, QFormLayout.ItemRole.FieldRole, self.paneToneSelection)

        self.paneToneCreation = QWidget(SettingsTonePage)
        self.paneToneCreation.setObjectName(u"paneToneCreation")
        self.layoutToneCreation = QHBoxLayout(self.paneToneCreation)
        self.layoutToneCreation.setObjectName(u"layoutToneCreation")
        self.layoutToneCreation.setContentsMargins(0, 0, 0, 0)
        self.labelNewToneKind = QLabel(self.paneToneCreation)
        self.labelNewToneKind.setObjectName(u"labelNewToneKind")

        self.layoutToneCreation.addWidget(self.labelNewToneKind)

        self.comboNewToneKind = QComboBox(self.paneToneCreation)
        self.comboNewToneKind.setObjectName(u"comboNewToneKind")

        self.layoutToneCreation.addWidget(self.comboNewToneKind)


        self.formToneCommon.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.paneToneCreation)

        self.labelToneName = QLabel(SettingsTonePage)
        self.labelToneName.setObjectName(u"labelToneName")

        self.formToneCommon.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelToneName)

        self.editToneName = QLineEdit(SettingsTonePage)
        self.editToneName.setObjectName(u"editToneName")

        self.formToneCommon.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editToneName)


        self.layoutRoot.addLayout(self.formToneCommon)

        self.stackToneEditor = QStackedWidget(SettingsTonePage)
        self.stackToneEditor.setObjectName(u"stackToneEditor")
        self.paneNormalTone = QWidget()
        self.paneNormalTone.setObjectName(u"paneNormalTone")
        self.layoutNormalTone = QVBoxLayout(self.paneNormalTone)
        self.layoutNormalTone.setObjectName(u"layoutNormalTone")
        self.layoutNormalTone.setContentsMargins(0, 0, 0, 0)
        self.labelTonePrompt = QLabel(self.paneNormalTone)
        self.labelTonePrompt.setObjectName(u"labelTonePrompt")

        self.layoutNormalTone.addWidget(self.labelTonePrompt)

        self.editTonePrompt = QPlainTextEdit(self.paneNormalTone)
        self.editTonePrompt.setObjectName(u"editTonePrompt")
        self.editTonePrompt.setMinimumHeight(180)
        self.editTonePrompt.setMaximumHeight(180)

        self.layoutNormalTone.addWidget(self.editTonePrompt)

        self.spacerNormalTone = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutNormalTone.addItem(self.spacerNormalTone)

        self.stackToneEditor.addWidget(self.paneNormalTone)
        self.paneConditionalTone = QWidget()
        self.paneConditionalTone.setObjectName(u"paneConditionalTone")
        self.layoutConditionalTone = QVBoxLayout(self.paneConditionalTone)
        self.layoutConditionalTone.setObjectName(u"layoutConditionalTone")
        self.layoutConditionalTone.setContentsMargins(0, 0, 0, 0)
        self.splitterTones = QSplitter(self.paneConditionalTone)
        self.splitterTones.setObjectName(u"splitterTones")
        self.splitterTones.setOrientation(Qt.Horizontal)
        self.paneBranches = QWidget(self.splitterTones)
        self.paneBranches.setObjectName(u"paneBranches")
        self.layoutBranches = QVBoxLayout(self.paneBranches)
        self.layoutBranches.setObjectName(u"layoutBranches")
        self.layoutBranches.setContentsMargins(0, 0, 4, 0)
        self.labelBranches = QLabel(self.paneBranches)
        self.labelBranches.setObjectName(u"labelBranches")

        self.layoutBranches.addWidget(self.labelBranches)

        self.treeToneBranches = QTreeWidget(self.paneBranches)
        self.treeToneBranches.setObjectName(u"treeToneBranches")
        self.treeToneBranches.setHeaderHidden(True)

        self.layoutBranches.addWidget(self.treeToneBranches)

        self.buttonAddToneBranch = QPushButton(self.paneBranches)
        self.buttonAddToneBranch.setObjectName(u"buttonAddToneBranch")

        self.layoutBranches.addWidget(self.buttonAddToneBranch)

        self.layoutBranchActions = QHBoxLayout()
        self.layoutBranchActions.setObjectName(u"layoutBranchActions")
        self.buttonDeleteBranch = QPushButton(self.paneBranches)
        self.buttonDeleteBranch.setObjectName(u"buttonDeleteBranch")

        self.layoutBranchActions.addWidget(self.buttonDeleteBranch)

        self.buttonBranchUp = QPushButton(self.paneBranches)
        self.buttonBranchUp.setObjectName(u"buttonBranchUp")

        self.layoutBranchActions.addWidget(self.buttonBranchUp)

        self.buttonBranchDown = QPushButton(self.paneBranches)
        self.buttonBranchDown.setObjectName(u"buttonBranchDown")

        self.layoutBranchActions.addWidget(self.buttonBranchDown)


        self.layoutBranches.addLayout(self.layoutBranchActions)

        self.labelBranchDepth = QLabel(self.paneBranches)
        self.labelBranchDepth.setObjectName(u"labelBranchDepth")
        self.labelBranchDepth.setWordWrap(True)

        self.layoutBranches.addWidget(self.labelBranchDepth)

        self.splitterTones.addWidget(self.paneBranches)
        self.scrollConditionEditor = QScrollArea(self.splitterTones)
        self.scrollConditionEditor.setObjectName(u"scrollConditionEditor")
        self.scrollConditionEditor.setFrameShape(QFrame.NoFrame)
        self.scrollConditionEditor.setWidgetResizable(True)
        self.paneCondition = QWidget()
        self.paneCondition.setObjectName(u"paneCondition")
        self.layoutCondition = QVBoxLayout(self.paneCondition)
        self.layoutCondition.setObjectName(u"layoutCondition")
        self.layoutCondition.setContentsMargins(4, 0, 0, 0)
        self.labelSelectBranch = QLabel(self.paneCondition)
        self.labelSelectBranch.setObjectName(u"labelSelectBranch")
        self.labelSelectBranch.setWordWrap(True)

        self.layoutCondition.addWidget(self.labelSelectBranch)

        self.paneExpressionEditor = QWidget(self.paneCondition)
        self.paneExpressionEditor.setObjectName(u"paneExpressionEditor")
        self.layoutExpressionEditor = QVBoxLayout(self.paneExpressionEditor)
        self.layoutExpressionEditor.setObjectName(u"layoutExpressionEditor")
        self.layoutExpressionEditor.setContentsMargins(0, 0, 0, 0)
        self.labelCondition = QLabel(self.paneExpressionEditor)
        self.labelCondition.setObjectName(u"labelCondition")

        self.layoutExpressionEditor.addWidget(self.labelCondition)

        self.treeExpressions = QTreeWidget(self.paneExpressionEditor)
        self.treeExpressions.setObjectName(u"treeExpressions")
        self.treeExpressions.setMinimumHeight(80)
        self.treeExpressions.setMaximumHeight(140)
        self.treeExpressions.setHeaderHidden(True)

        self.layoutExpressionEditor.addWidget(self.treeExpressions)

        self.layoutExpressionAdd = QHBoxLayout()
        self.layoutExpressionAdd.setObjectName(u"layoutExpressionAdd")
        self.buttonAddCondition = QPushButton(self.paneExpressionEditor)
        self.buttonAddCondition.setObjectName(u"buttonAddCondition")

        self.layoutExpressionAdd.addWidget(self.buttonAddCondition)

        self.buttonAddGroup = QPushButton(self.paneExpressionEditor)
        self.buttonAddGroup.setObjectName(u"buttonAddGroup")

        self.layoutExpressionAdd.addWidget(self.buttonAddGroup)


        self.layoutExpressionEditor.addLayout(self.layoutExpressionAdd)

        self.layoutExpressionActions = QHBoxLayout()
        self.layoutExpressionActions.setObjectName(u"layoutExpressionActions")
        self.buttonToggleNot = QPushButton(self.paneExpressionEditor)
        self.buttonToggleNot.setObjectName(u"buttonToggleNot")

        self.layoutExpressionActions.addWidget(self.buttonToggleNot)

        self.buttonDeleteExpression = QPushButton(self.paneExpressionEditor)
        self.buttonDeleteExpression.setObjectName(u"buttonDeleteExpression")

        self.layoutExpressionActions.addWidget(self.buttonDeleteExpression)

        self.buttonExpressionUp = QPushButton(self.paneExpressionEditor)
        self.buttonExpressionUp.setObjectName(u"buttonExpressionUp")

        self.layoutExpressionActions.addWidget(self.buttonExpressionUp)

        self.buttonExpressionDown = QPushButton(self.paneExpressionEditor)
        self.buttonExpressionDown.setObjectName(u"buttonExpressionDown")

        self.layoutExpressionActions.addWidget(self.buttonExpressionDown)


        self.layoutExpressionEditor.addLayout(self.layoutExpressionActions)

        self.formPredicate = QFormLayout()
        self.formPredicate.setObjectName(u"formPredicate")
        self.labelOperator = QLabel(self.paneExpressionEditor)
        self.labelOperator.setObjectName(u"labelOperator")

        self.formPredicate.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelOperator)

        self.comboToneOperator = QComboBox(self.paneExpressionEditor)
        self.comboToneOperator.setObjectName(u"comboToneOperator")

        self.formPredicate.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboToneOperator)

        self.labelTarget = QLabel(self.paneExpressionEditor)
        self.labelTarget.setObjectName(u"labelTarget")

        self.formPredicate.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelTarget)

        self.comboToneTarget = QComboBox(self.paneExpressionEditor)
        self.comboToneTarget.setObjectName(u"comboToneTarget")

        self.formPredicate.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboToneTarget)

        self.labelComparison = QLabel(self.paneExpressionEditor)
        self.labelComparison.setObjectName(u"labelComparison")

        self.formPredicate.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelComparison)

        self.comboToneComparison = QComboBox(self.paneExpressionEditor)
        self.comboToneComparison.setObjectName(u"comboToneComparison")

        self.formPredicate.setWidget(2, QFormLayout.ItemRole.FieldRole, self.comboToneComparison)

        self.labelValue = QLabel(self.paneExpressionEditor)
        self.labelValue.setObjectName(u"labelValue")

        self.formPredicate.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelValue)

        self.editToneValue = QLineEdit(self.paneExpressionEditor)
        self.editToneValue.setObjectName(u"editToneValue")

        self.formPredicate.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editToneValue)


        self.layoutExpressionEditor.addLayout(self.formPredicate)

        self.labelConditionError = QLabel(self.paneExpressionEditor)
        self.labelConditionError.setObjectName(u"labelConditionError")
        self.labelConditionError.setWordWrap(True)
        self.labelConditionError.setTextFormat(Qt.PlainText)

        self.layoutExpressionEditor.addWidget(self.labelConditionError)

        self.labelPreview = QLabel(self.paneExpressionEditor)
        self.labelPreview.setObjectName(u"labelPreview")

        self.layoutExpressionEditor.addWidget(self.labelPreview)

        self.editExpressionPreview = QPlainTextEdit(self.paneExpressionEditor)
        self.editExpressionPreview.setObjectName(u"editExpressionPreview")
        self.editExpressionPreview.setReadOnly(True)
        self.editExpressionPreview.setMaximumHeight(55)

        self.layoutExpressionEditor.addWidget(self.editExpressionPreview)


        self.layoutCondition.addWidget(self.paneExpressionEditor)

        self.paneToneOutput = QWidget(self.paneCondition)
        self.paneToneOutput.setObjectName(u"paneToneOutput")
        self.layoutToneOutput = QHBoxLayout(self.paneToneOutput)
        self.layoutToneOutput.setObjectName(u"layoutToneOutput")
        self.layoutToneOutput.setContentsMargins(0, 0, 0, 0)
        self.labelOutputTone = QLabel(self.paneToneOutput)
        self.labelOutputTone.setObjectName(u"labelOutputTone")

        self.layoutToneOutput.addWidget(self.labelOutputTone)

        self.comboToneOutput = QComboBox(self.paneToneOutput)
        self.comboToneOutput.setObjectName(u"comboToneOutput")

        self.layoutToneOutput.addWidget(self.comboToneOutput)


        self.layoutCondition.addWidget(self.paneToneOutput)

        self.spacerConditionEditor = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutCondition.addItem(self.spacerConditionEditor)

        self.scrollConditionEditor.setWidget(self.paneCondition)
        self.splitterTones.addWidget(self.scrollConditionEditor)

        self.layoutConditionalTone.addWidget(self.splitterTones)

        self.stackToneEditor.addWidget(self.paneConditionalTone)
        self.paneEmptyTone = QWidget()
        self.paneEmptyTone.setObjectName(u"paneEmptyTone")
        self.layoutEmptyTone = QVBoxLayout(self.paneEmptyTone)
        self.layoutEmptyTone.setObjectName(u"layoutEmptyTone")
        self.labelEmptyTone = QLabel(self.paneEmptyTone)
        self.labelEmptyTone.setObjectName(u"labelEmptyTone")
        self.labelEmptyTone.setWordWrap(True)

        self.layoutEmptyTone.addWidget(self.labelEmptyTone)

        self.spacerEmptyTone = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutEmptyTone.addItem(self.spacerEmptyTone)

        self.stackToneEditor.addWidget(self.paneEmptyTone)

        self.layoutRoot.addWidget(self.stackToneEditor)

        self.labelRulesError = QLabel(SettingsTonePage)
        self.labelRulesError.setObjectName(u"labelRulesError")
        self.labelRulesError.setWordWrap(True)
        self.labelRulesError.setTextFormat(Qt.PlainText)

        self.layoutRoot.addWidget(self.labelRulesError)

        self.layoutToneActions = QHBoxLayout()
        self.layoutToneActions.setObjectName(u"layoutToneActions")
        self.buttonDeleteTone = QPushButton(SettingsTonePage)
        self.buttonDeleteTone.setObjectName(u"buttonDeleteTone")

        self.layoutToneActions.addWidget(self.buttonDeleteTone)

        self.spacerToneActions = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutToneActions.addItem(self.spacerToneActions)


        self.layoutRoot.addLayout(self.layoutToneActions)


        self.retranslateUi(SettingsTonePage)

        QMetaObject.connectSlotsByName(SettingsTonePage)
    # setupUi

    def retranslateUi(self, SettingsTonePage):
        self.labelToneSelection.setText(QCoreApplication.translate("SettingsTonePage", u"\u53e3\u8abf\uff1a", None))
        self.labelNewToneKind.setText(QCoreApplication.translate("SettingsTonePage", u"\u7a2e\u985e\uff1a", None))
        self.labelToneName.setText(QCoreApplication.translate("SettingsTonePage", u"\u53e3\u8abf\u540d\uff1a", None))
        self.labelTonePrompt.setText(QCoreApplication.translate("SettingsTonePage", u"\u6307\u793a\u30d7\u30ed\u30f3\u30d7\u30c8\uff1a", None))
        self.labelBranches.setText(QCoreApplication.translate("SettingsTonePage", u"\u5206\u5c90\uff08\u4e0a\u304b\u3089\u5224\u5b9a\uff09", None))
        ___qtreewidgetitem = self.treeToneBranches.headerItem()
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("SettingsTonePage", u"\u5206\u5c90", None))
        self.buttonAddToneBranch.setText(QCoreApplication.translate("SettingsTonePage", u"\u300c\u3082\u3057\uff5e\u306a\u3089\u300d\u3092\u8ffd\u52a0", None))
        self.buttonDeleteBranch.setText(QCoreApplication.translate("SettingsTonePage", u"\u5206\u5c90\u3092\u524a\u9664", None))
        self.buttonBranchUp.setText(QCoreApplication.translate("SettingsTonePage", u"\u2191", None))
        self.buttonBranchDown.setText(QCoreApplication.translate("SettingsTonePage", u"\u2193", None))
        self.labelBranchDepth.setText("")
        self.labelSelectBranch.setText(QCoreApplication.translate("SettingsTonePage", u"\u5206\u5c90\u3092\u9078\u629e\u3057\u3066\u6761\u4ef6\u3092\u7de8\u96c6\u3057\u3066\u304f\u3060\u3055\u3044\u3002", None))
        self.labelCondition.setText(QCoreApplication.translate("SettingsTonePage", u"\u9078\u629e\u3057\u305f\u5206\u5c90\u306e\u6761\u4ef6", None))
        ___qtreewidgetitem1 = self.treeExpressions.headerItem()
        ___qtreewidgetitem1.setText(0, QCoreApplication.translate("SettingsTonePage", u"\u6761\u4ef6\u5f0f", None))
        self.buttonAddCondition.setText(QCoreApplication.translate("SettingsTonePage", u"\u6761\u4ef6\u8ffd\u52a0", None))
        self.buttonAddGroup.setText(QCoreApplication.translate("SettingsTonePage", u"\u30b0\u30eb\u30fc\u30d7\u8ffd\u52a0", None))
        self.buttonToggleNot.setText(QCoreApplication.translate("SettingsTonePage", u"NOT", None))
#if QT_CONFIG(tooltip)
        self.buttonToggleNot.setToolTip(QCoreApplication.translate("SettingsTonePage", u"NOT\u3067\u56f2\u3080\uff0f\u89e3\u9664", None))
#endif // QT_CONFIG(tooltip)
        self.buttonDeleteExpression.setText(QCoreApplication.translate("SettingsTonePage", u"\u6761\u4ef6\u524a\u9664", None))
        self.buttonExpressionUp.setText(QCoreApplication.translate("SettingsTonePage", u"\u2191", None))
        self.buttonExpressionDown.setText(QCoreApplication.translate("SettingsTonePage", u"\u2193", None))
        self.labelOperator.setText(QCoreApplication.translate("SettingsTonePage", u"\u6f14\u7b97\u5b50\uff1a", None))
        self.labelTarget.setText(QCoreApplication.translate("SettingsTonePage", u"\u5bfe\u8c61\uff1a", None))
        self.labelComparison.setText(QCoreApplication.translate("SettingsTonePage", u"\u5224\u5b9a\u65b9\u6cd5\uff1a", None))
        self.labelValue.setText(QCoreApplication.translate("SettingsTonePage", u"\u6587\u5b57\u5217\uff1a", None))
        self.labelConditionError.setText("")
        self.labelPreview.setText(QCoreApplication.translate("SettingsTonePage", u"\u6761\u4ef6\u5f0f\u306e\u30d7\u30ec\u30d3\u30e5\u30fc", None))
        self.labelOutputTone.setText(QCoreApplication.translate("SettingsTonePage", u"\u53e3\u8abf\uff1a", None))
        self.labelEmptyTone.setText(QCoreApplication.translate("SettingsTonePage", u"\u53e3\u8abf\u3092\u9078\u629e\u3059\u308b\u304b\u3001\u300c\uff0b\u65b0\u3057\u3044\u53e3\u8abf\u2026\u300d\u304b\u3089\u4f5c\u6210\u3057\u3066\u304f\u3060\u3055\u3044\u3002", None))
        self.labelRulesError.setText("")
        self.buttonDeleteTone.setText(QCoreApplication.translate("SettingsTonePage", u"\u53e3\u8abf\u3092\u524a\u9664", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SettingsTonePage
