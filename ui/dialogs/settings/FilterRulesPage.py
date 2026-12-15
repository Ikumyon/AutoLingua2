# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FilterRulesPage.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QHBoxLayout,
    QHeaderView, QLabel, QPushButton, QSizePolicy,
    QSpacerItem, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_SettingsFilterRulesPage(object):
    def setupUi(self, SettingsFilterRulesPage):
        if not SettingsFilterRulesPage.objectName():
            SettingsFilterRulesPage.setObjectName(u"SettingsFilterRulesPage")
        SettingsFilterRulesPage.resize(680, 550)
        self.layoutFilterRules = QVBoxLayout(SettingsFilterRulesPage)
        self.layoutFilterRules.setObjectName(u"layoutFilterRules")
        self.layoutRuleHeader = QHBoxLayout()
        self.layoutRuleHeader.setObjectName(u"layoutRuleHeader")
        self.labelRuleAdapter = QLabel(SettingsFilterRulesPage)
        self.labelRuleAdapter.setObjectName(u"labelRuleAdapter")

        self.layoutRuleHeader.addWidget(self.labelRuleAdapter)

        self.comboRuleGame = QComboBox(SettingsFilterRulesPage)
        self.comboRuleGame.setObjectName(u"comboRuleGame")

        self.layoutRuleHeader.addWidget(self.comboRuleGame)

        self.spacerRuleHeader = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutRuleHeader.addItem(self.spacerRuleHeader)


        self.layoutFilterRules.addLayout(self.layoutRuleHeader)

        self.tableFilterRules = QTableWidget(SettingsFilterRulesPage)
        self.tableFilterRules.setObjectName(u"tableFilterRules")
        self.tableFilterRules.setAlternatingRowColors(True)
        self.tableFilterRules.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tableFilterRules.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        self.layoutFilterRules.addWidget(self.tableFilterRules)

        self.layoutRuleButtons = QHBoxLayout()
        self.layoutRuleButtons.setObjectName(u"layoutRuleButtons")
        self.buttonAddRule = QPushButton(SettingsFilterRulesPage)
        self.buttonAddRule.setObjectName(u"buttonAddRule")

        self.layoutRuleButtons.addWidget(self.buttonAddRule)

        self.buttonRemoveRule = QPushButton(SettingsFilterRulesPage)
        self.buttonRemoveRule.setObjectName(u"buttonRemoveRule")

        self.layoutRuleButtons.addWidget(self.buttonRemoveRule)

        self.spacerRuleButtons = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutRuleButtons.addItem(self.spacerRuleButtons)

        self.buttonResetRules = QPushButton(SettingsFilterRulesPage)
        self.buttonResetRules.setObjectName(u"buttonResetRules")

        self.layoutRuleButtons.addWidget(self.buttonResetRules)


        self.layoutFilterRules.addLayout(self.layoutRuleButtons)


        self.retranslateUi(SettingsFilterRulesPage)

        QMetaObject.connectSlotsByName(SettingsFilterRulesPage)
    # setupUi

    def retranslateUi(self, SettingsFilterRulesPage):
        self.labelRuleAdapter.setText(QCoreApplication.translate("SettingsFilterRulesPage", u"\u5bfe\u8c61\u30b2\u30fc\u30e0:", None))
        self.buttonAddRule.setText(QCoreApplication.translate("SettingsFilterRulesPage", u"\uff0b \u30eb\u30fc\u30eb\u8ffd\u52a0", None))
        self.buttonRemoveRule.setText(QCoreApplication.translate("SettingsFilterRulesPage", u"\u4e00 \u9078\u629e\u3057\u305f\u30eb\u30fc\u30eb\u3092\u524a\u9664", None))
        self.buttonResetRules.setText(QCoreApplication.translate("SettingsFilterRulesPage", u"\u3053\u306e\u30b2\u30fc\u30e0\u306e\u521d\u671f\u5024\u306b\u623b\u3059", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SettingsFilterRulesPage
