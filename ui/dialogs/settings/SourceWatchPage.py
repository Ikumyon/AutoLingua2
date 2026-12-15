# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SourceWatchPage.ui'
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
from PySide6.QtWidgets import (QApplication, QGroupBox, QHBoxLayout, QLabel,
    QPushButton, QScrollArea, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_SettingsSourceWatchPage(object):
    def setupUi(self, SettingsSourceWatchPage):
        if not SettingsSourceWatchPage.objectName():
            SettingsSourceWatchPage.setObjectName(u"SettingsSourceWatchPage")
        SettingsSourceWatchPage.resize(760, 600)
        SettingsSourceWatchPage.setWidgetResizable(True)
        self.sourceWatchSettingsContents = QWidget()
        self.sourceWatchSettingsContents.setObjectName(u"sourceWatchSettingsContents")
        self.layoutSourceWatchSettings = QVBoxLayout(self.sourceWatchSettingsContents)
        self.layoutSourceWatchSettings.setSpacing(16)
        self.layoutSourceWatchSettings.setObjectName(u"layoutSourceWatchSettings")
        self.groupSourceWatchDashboard = QGroupBox(self.sourceWatchSettingsContents)
        self.groupSourceWatchDashboard.setObjectName(u"groupSourceWatchDashboard")
        self.layoutSourceWatchDashboard = QVBoxLayout(self.groupSourceWatchDashboard)
        self.layoutSourceWatchDashboard.setSpacing(12)
        self.layoutSourceWatchDashboard.setObjectName(u"layoutSourceWatchDashboard")
        self.layoutSourceWatchStatus = QHBoxLayout()
        self.layoutSourceWatchStatus.setSpacing(6)
        self.layoutSourceWatchStatus.setObjectName(u"layoutSourceWatchStatus")
        self.labelSourceWatchIndicator = QLabel(self.groupSourceWatchDashboard)
        self.labelSourceWatchIndicator.setObjectName(u"labelSourceWatchIndicator")
        self.labelSourceWatchIndicator.setMinimumSize(QSize(14, 14))
        self.labelSourceWatchIndicator.setMaximumSize(QSize(14, 14))
        self.labelSourceWatchIndicator.setAlignment(Qt.AlignCenter)

        self.layoutSourceWatchStatus.addWidget(self.labelSourceWatchIndicator)

        self.labelSourceWatchStatus = QLabel(self.groupSourceWatchDashboard)
        self.labelSourceWatchStatus.setObjectName(u"labelSourceWatchStatus")
        self.labelSourceWatchStatus.setWordWrap(True)

        self.layoutSourceWatchStatus.addWidget(self.labelSourceWatchStatus)

        self.spacerSourceWatchStatus = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutSourceWatchStatus.addItem(self.spacerSourceWatchStatus)


        self.layoutSourceWatchDashboard.addLayout(self.layoutSourceWatchStatus)

        self.layoutSourceWatchSummary = QHBoxLayout()
        self.layoutSourceWatchSummary.setObjectName(u"layoutSourceWatchSummary")
        self.labelSourceWatchTargetCount = QLabel(self.groupSourceWatchDashboard)
        self.labelSourceWatchTargetCount.setObjectName(u"labelSourceWatchTargetCount")
        self.labelSourceWatchTargetCount.setWordWrap(True)

        self.layoutSourceWatchSummary.addWidget(self.labelSourceWatchTargetCount)

        self.labelSourceWatchErrorCount = QLabel(self.groupSourceWatchDashboard)
        self.labelSourceWatchErrorCount.setObjectName(u"labelSourceWatchErrorCount")
        self.labelSourceWatchErrorCount.setWordWrap(True)

        self.layoutSourceWatchSummary.addWidget(self.labelSourceWatchErrorCount)

        self.labelSourceWatchPendingCount = QLabel(self.groupSourceWatchDashboard)
        self.labelSourceWatchPendingCount.setObjectName(u"labelSourceWatchPendingCount")
        self.labelSourceWatchPendingCount.setWordWrap(True)

        self.layoutSourceWatchSummary.addWidget(self.labelSourceWatchPendingCount)


        self.layoutSourceWatchDashboard.addLayout(self.layoutSourceWatchSummary)

        self.layoutSourceWatchActions = QHBoxLayout()
        self.layoutSourceWatchActions.setObjectName(u"layoutSourceWatchActions")
        self.spacerSourceWatchActions = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutSourceWatchActions.addItem(self.spacerSourceWatchActions)

        self.buttonSourceWatchToggle = QPushButton(self.groupSourceWatchDashboard)
        self.buttonSourceWatchToggle.setObjectName(u"buttonSourceWatchToggle")

        self.layoutSourceWatchActions.addWidget(self.buttonSourceWatchToggle)

        self.buttonSourceWatchAdd = QPushButton(self.groupSourceWatchDashboard)
        self.buttonSourceWatchAdd.setObjectName(u"buttonSourceWatchAdd")

        self.layoutSourceWatchActions.addWidget(self.buttonSourceWatchAdd)


        self.layoutSourceWatchDashboard.addLayout(self.layoutSourceWatchActions)

        self.widgetSourceWatchTargets = QWidget(self.groupSourceWatchDashboard)
        self.widgetSourceWatchTargets.setObjectName(u"widgetSourceWatchTargets")
        self.layoutSourceWatchTargets = QVBoxLayout(self.widgetSourceWatchTargets)
        self.layoutSourceWatchTargets.setSpacing(12)
        self.layoutSourceWatchTargets.setObjectName(u"layoutSourceWatchTargets")
        self.layoutSourceWatchTargets.setContentsMargins(0, 0, 0, 0)

        self.layoutSourceWatchDashboard.addWidget(self.widgetSourceWatchTargets)


        self.layoutSourceWatchSettings.addWidget(self.groupSourceWatchDashboard)

        self.spacerSourceWatchSettingsBottom = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutSourceWatchSettings.addItem(self.spacerSourceWatchSettingsBottom)

        SettingsSourceWatchPage.setWidget(self.sourceWatchSettingsContents)

        self.retranslateUi(SettingsSourceWatchPage)

        QMetaObject.connectSlotsByName(SettingsSourceWatchPage)
    # setupUi

    def retranslateUi(self, SettingsSourceWatchPage):
        self.groupSourceWatchDashboard.setTitle(QCoreApplication.translate("SettingsSourceWatchPage", u"\u7ffb\u8a33\u5143\u30d5\u30a9\u30eb\u30c0\u76e3\u8996", None))
        self.labelSourceWatchIndicator.setText("")
        self.labelSourceWatchIndicator.setProperty(u"watchState", QCoreApplication.translate("SettingsSourceWatchPage", u"stopped", None))
        self.labelSourceWatchStatus.setText(QCoreApplication.translate("SettingsSourceWatchPage", u"\u76e3\u8996\u72b6\u614b\uff1a\u505c\u6b62\u4e2d", None))
        self.labelSourceWatchTargetCount.setText(QCoreApplication.translate("SettingsSourceWatchPage", u"\u767b\u9332\u5bfe\u8c61\uff1a3\u4ef6", None))
        self.labelSourceWatchErrorCount.setText(QCoreApplication.translate("SettingsSourceWatchPage", u"\u30a8\u30e9\u30fc\uff1a1\u4ef6", None))
        self.labelSourceWatchPendingCount.setText(QCoreApplication.translate("SettingsSourceWatchPage", u"\u4fdd\u7559\u4e2d\u306e\u66f4\u65b0\uff1a2\u4ef6", None))
        self.buttonSourceWatchToggle.setText(QCoreApplication.translate("SettingsSourceWatchPage", u"\u76e3\u8996\u3092\u505c\u6b62", None))
        self.buttonSourceWatchAdd.setText(QCoreApplication.translate("SettingsSourceWatchPage", u"\uff0b \u76e3\u8996\u5bfe\u8c61\u3092\u8ffd\u52a0", None))
        pass
    # retranslateUi


from PySide6.QtWidgets import QScrollArea as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SettingsSourceWatchPage
