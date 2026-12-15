# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'UpdateDialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QHBoxLayout,
    QLabel, QPlainTextEdit, QProgressBar, QPushButton,
    QSizePolicy, QSpacerItem, QStackedWidget, QVBoxLayout,
    QWidget)

class Ui_UpdateDialog(object):
    def setupUi(self, UpdateDialog):
        if not UpdateDialog.objectName():
            UpdateDialog.setObjectName(u"UpdateDialog")
        UpdateDialog.resize(520, 420)
        UpdateDialog.setMinimumSize(QSize(460, 360))
        self.layoutRoot = QVBoxLayout(UpdateDialog)
        self.layoutRoot.setSpacing(16)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.layoutRoot.setContentsMargins(24, 24, 24, 20)
        self.buttonGuideUpdate = QPushButton(UpdateDialog)
        self.buttonGuideUpdate.setObjectName(u"buttonGuideUpdate")
        self.buttonGuideUpdate.setAutoDefault(False)

        self.layoutRoot.addWidget(self.buttonGuideUpdate)

        self.stackUpdate = QStackedWidget(UpdateDialog)
        self.stackUpdate.setObjectName(u"stackUpdate")
        self.pageChecking = QWidget()
        self.pageChecking.setObjectName(u"pageChecking")
        self.layoutChecking = QVBoxLayout(self.pageChecking)
        self.layoutChecking.setSpacing(16)
        self.layoutChecking.setObjectName(u"layoutChecking")
        self.layoutChecking.setContentsMargins(0, 0, 0, 0)
        self.labelCheckingStatus = QLabel(self.pageChecking)
        self.labelCheckingStatus.setObjectName(u"labelCheckingStatus")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.labelCheckingStatus.setFont(font)
        self.labelCheckingStatus.setWordWrap(True)

        self.layoutChecking.addWidget(self.labelCheckingStatus)

        self.layoutCheckingVersion = QFormLayout()
        self.layoutCheckingVersion.setObjectName(u"layoutCheckingVersion")
        self.layoutCheckingVersion.setHorizontalSpacing(24)
        self.labelCheckingVersionTitle = QLabel(self.pageChecking)
        self.labelCheckingVersionTitle.setObjectName(u"labelCheckingVersionTitle")

        self.layoutCheckingVersion.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelCheckingVersionTitle)

        self.labelCheckingVersion = QLabel(self.pageChecking)
        self.labelCheckingVersion.setObjectName(u"labelCheckingVersion")
        self.labelCheckingVersion.setText(u"\u2014")
        self.labelCheckingVersion.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.layoutCheckingVersion.setWidget(0, QFormLayout.ItemRole.FieldRole, self.labelCheckingVersion)


        self.layoutChecking.addLayout(self.layoutCheckingVersion)

        self.progressChecking = QProgressBar(self.pageChecking)
        self.progressChecking.setObjectName(u"progressChecking")
        self.progressChecking.setMinimum(0)
        self.progressChecking.setMaximum(0)
        self.progressChecking.setValue(0)
        self.progressChecking.setTextVisible(False)

        self.layoutChecking.addWidget(self.progressChecking)

        self.spacerChecking = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutChecking.addItem(self.spacerChecking)

        self.layoutCheckingActions = QHBoxLayout()
        self.layoutCheckingActions.setObjectName(u"layoutCheckingActions")
        self.spacerCheckingActions = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutCheckingActions.addItem(self.spacerCheckingActions)

        self.buttonCloseChecking = QPushButton(self.pageChecking)
        self.buttonCloseChecking.setObjectName(u"buttonCloseChecking")
        self.buttonCloseChecking.setAutoDefault(False)

        self.layoutCheckingActions.addWidget(self.buttonCloseChecking)


        self.layoutChecking.addLayout(self.layoutCheckingActions)

        self.stackUpdate.addWidget(self.pageChecking)
        self.pageAvailable = QWidget()
        self.pageAvailable.setObjectName(u"pageAvailable")
        self.layoutAvailable = QVBoxLayout(self.pageAvailable)
        self.layoutAvailable.setSpacing(16)
        self.layoutAvailable.setObjectName(u"layoutAvailable")
        self.layoutAvailable.setContentsMargins(0, 0, 0, 0)
        self.labelStatus = QLabel(self.pageAvailable)
        self.labelStatus.setObjectName(u"labelStatus")
        self.labelStatus.setFont(font)
        self.labelStatus.setWordWrap(True)

        self.layoutAvailable.addWidget(self.labelStatus)

        self.layoutVersionInfo = QFormLayout()
        self.layoutVersionInfo.setObjectName(u"layoutVersionInfo")
        self.layoutVersionInfo.setHorizontalSpacing(24)
        self.layoutVersionInfo.setVerticalSpacing(8)
        self.labelCurrentVersionTitle = QLabel(self.pageAvailable)
        self.labelCurrentVersionTitle.setObjectName(u"labelCurrentVersionTitle")

        self.layoutVersionInfo.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelCurrentVersionTitle)

        self.labelCurrentVersion = QLabel(self.pageAvailable)
        self.labelCurrentVersion.setObjectName(u"labelCurrentVersion")
        self.labelCurrentVersion.setText(u"\u2014")
        self.labelCurrentVersion.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.layoutVersionInfo.setWidget(0, QFormLayout.ItemRole.FieldRole, self.labelCurrentVersion)

        self.labelLatestVersionTitle = QLabel(self.pageAvailable)
        self.labelLatestVersionTitle.setObjectName(u"labelLatestVersionTitle")

        self.layoutVersionInfo.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelLatestVersionTitle)

        self.labelLatestVersion = QLabel(self.pageAvailable)
        self.labelLatestVersion.setObjectName(u"labelLatestVersion")
        self.labelLatestVersion.setText(u"\u2014")
        self.labelLatestVersion.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.layoutVersionInfo.setWidget(1, QFormLayout.ItemRole.FieldRole, self.labelLatestVersion)

        self.labelPublishedAtTitle = QLabel(self.pageAvailable)
        self.labelPublishedAtTitle.setObjectName(u"labelPublishedAtTitle")

        self.layoutVersionInfo.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelPublishedAtTitle)

        self.labelPublishedAt = QLabel(self.pageAvailable)
        self.labelPublishedAt.setObjectName(u"labelPublishedAt")
        self.labelPublishedAt.setText(u"\u2014")

        self.layoutVersionInfo.setWidget(2, QFormLayout.ItemRole.FieldRole, self.labelPublishedAt)

        self.labelDownloadSizeTitle = QLabel(self.pageAvailable)
        self.labelDownloadSizeTitle.setObjectName(u"labelDownloadSizeTitle")

        self.layoutVersionInfo.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelDownloadSizeTitle)

        self.labelDownloadSize = QLabel(self.pageAvailable)
        self.labelDownloadSize.setObjectName(u"labelDownloadSize")
        self.labelDownloadSize.setText(u"\u2014")

        self.layoutVersionInfo.setWidget(3, QFormLayout.ItemRole.FieldRole, self.labelDownloadSize)


        self.layoutAvailable.addLayout(self.layoutVersionInfo)

        self.layoutReleaseNotes = QVBoxLayout()
        self.layoutReleaseNotes.setSpacing(8)
        self.layoutReleaseNotes.setObjectName(u"layoutReleaseNotes")
        self.labelReleaseNotesTitle = QLabel(self.pageAvailable)
        self.labelReleaseNotesTitle.setObjectName(u"labelReleaseNotesTitle")

        self.layoutReleaseNotes.addWidget(self.labelReleaseNotesTitle)

        self.textReleaseNotes = QPlainTextEdit(self.pageAvailable)
        self.textReleaseNotes.setObjectName(u"textReleaseNotes")
        self.textReleaseNotes.setMinimumSize(QSize(0, 120))
        self.textReleaseNotes.setReadOnly(True)

        self.layoutReleaseNotes.addWidget(self.textReleaseNotes)


        self.layoutAvailable.addLayout(self.layoutReleaseNotes)

        self.layoutActions = QHBoxLayout()
        self.layoutActions.setSpacing(8)
        self.layoutActions.setObjectName(u"layoutActions")
        self.spacerActions = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutActions.addItem(self.spacerActions)

        self.buttonLater = QPushButton(self.pageAvailable)
        self.buttonLater.setObjectName(u"buttonLater")
        self.buttonLater.setAutoDefault(False)

        self.layoutActions.addWidget(self.buttonLater)

        self.buttonDownload = QPushButton(self.pageAvailable)
        self.buttonDownload.setObjectName(u"buttonDownload")
        self.buttonDownload.setAutoDefault(False)

        self.layoutActions.addWidget(self.buttonDownload)


        self.layoutAvailable.addLayout(self.layoutActions)

        self.stackUpdate.addWidget(self.pageAvailable)
        self.pageLatest = QWidget()
        self.pageLatest.setObjectName(u"pageLatest")
        self.layoutLatest = QVBoxLayout(self.pageLatest)
        self.layoutLatest.setSpacing(16)
        self.layoutLatest.setObjectName(u"layoutLatest")
        self.layoutLatest.setContentsMargins(0, 0, 0, 0)
        self.labelLatestStatus = QLabel(self.pageLatest)
        self.labelLatestStatus.setObjectName(u"labelLatestStatus")
        self.labelLatestStatus.setFont(font)
        self.labelLatestStatus.setWordWrap(True)

        self.layoutLatest.addWidget(self.labelLatestStatus)

        self.layoutInstalledVersion = QFormLayout()
        self.layoutInstalledVersion.setObjectName(u"layoutInstalledVersion")
        self.layoutInstalledVersion.setHorizontalSpacing(24)
        self.labelInstalledVersionTitle = QLabel(self.pageLatest)
        self.labelInstalledVersionTitle.setObjectName(u"labelInstalledVersionTitle")

        self.layoutInstalledVersion.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelInstalledVersionTitle)

        self.labelInstalledVersion = QLabel(self.pageLatest)
        self.labelInstalledVersion.setObjectName(u"labelInstalledVersion")
        self.labelInstalledVersion.setText(u"\u2014")
        self.labelInstalledVersion.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.layoutInstalledVersion.setWidget(0, QFormLayout.ItemRole.FieldRole, self.labelInstalledVersion)


        self.layoutLatest.addLayout(self.layoutInstalledVersion)

        self.spacerLatest = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutLatest.addItem(self.spacerLatest)

        self.layoutLatestActions = QHBoxLayout()
        self.layoutLatestActions.setObjectName(u"layoutLatestActions")
        self.spacerLatestActions = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutLatestActions.addItem(self.spacerLatestActions)

        self.buttonCloseLatest = QPushButton(self.pageLatest)
        self.buttonCloseLatest.setObjectName(u"buttonCloseLatest")
        self.buttonCloseLatest.setAutoDefault(False)

        self.layoutLatestActions.addWidget(self.buttonCloseLatest)


        self.layoutLatest.addLayout(self.layoutLatestActions)

        self.stackUpdate.addWidget(self.pageLatest)
        self.pageError = QWidget()
        self.pageError.setObjectName(u"pageError")
        self.layoutError = QVBoxLayout(self.pageError)
        self.layoutError.setSpacing(16)
        self.layoutError.setObjectName(u"layoutError")
        self.layoutError.setContentsMargins(0, 0, 0, 0)
        self.labelErrorStatus = QLabel(self.pageError)
        self.labelErrorStatus.setObjectName(u"labelErrorStatus")
        self.labelErrorStatus.setFont(font)
        self.labelErrorStatus.setWordWrap(True)

        self.layoutError.addWidget(self.labelErrorStatus)

        self.textErrorDetail = QPlainTextEdit(self.pageError)
        self.textErrorDetail.setObjectName(u"textErrorDetail")
        self.textErrorDetail.setReadOnly(True)

        self.layoutError.addWidget(self.textErrorDetail)

        self.layoutErrorActions = QHBoxLayout()
        self.layoutErrorActions.setSpacing(8)
        self.layoutErrorActions.setObjectName(u"layoutErrorActions")
        self.spacerErrorActions = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutErrorActions.addItem(self.spacerErrorActions)

        self.buttonCloseError = QPushButton(self.pageError)
        self.buttonCloseError.setObjectName(u"buttonCloseError")
        self.buttonCloseError.setAutoDefault(False)

        self.layoutErrorActions.addWidget(self.buttonCloseError)

        self.buttonRetry = QPushButton(self.pageError)
        self.buttonRetry.setObjectName(u"buttonRetry")
        self.buttonRetry.setAutoDefault(False)

        self.layoutErrorActions.addWidget(self.buttonRetry)


        self.layoutError.addLayout(self.layoutErrorActions)

        self.stackUpdate.addWidget(self.pageError)

        self.layoutRoot.addWidget(self.stackUpdate)

#if QT_CONFIG(shortcut)
        self.labelReleaseNotesTitle.setBuddy(self.textReleaseNotes)
#endif // QT_CONFIG(shortcut)
        QWidget.setTabOrder(self.buttonCloseChecking, self.textReleaseNotes)
        QWidget.setTabOrder(self.textReleaseNotes, self.buttonLater)
        QWidget.setTabOrder(self.buttonLater, self.buttonDownload)
        QWidget.setTabOrder(self.buttonDownload, self.buttonCloseLatest)
        QWidget.setTabOrder(self.buttonCloseLatest, self.textErrorDetail)
        QWidget.setTabOrder(self.textErrorDetail, self.buttonCloseError)
        QWidget.setTabOrder(self.buttonCloseError, self.buttonRetry)

        self.retranslateUi(UpdateDialog)
        self.buttonCloseChecking.clicked.connect(UpdateDialog.reject)
        self.buttonCloseLatest.clicked.connect(UpdateDialog.reject)
        self.buttonCloseError.clicked.connect(UpdateDialog.reject)
        self.buttonLater.clicked.connect(UpdateDialog.reject)

        self.stackUpdate.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(UpdateDialog)
    # setupUi

    def retranslateUi(self, UpdateDialog):
        UpdateDialog.setWindowTitle(QCoreApplication.translate("UpdateDialog", u"\u30bd\u30d5\u30c8\u30a6\u30a7\u30a2\u306e\u66f4\u65b0", None))
        self.buttonGuideUpdate.setText(QCoreApplication.translate("UpdateDialog", u"\u66f4\u65b0\u30fb\u5bfe\u51e6\u65b9\u6cd5", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideUpdate.setToolTip(QCoreApplication.translate("UpdateDialog", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.labelCheckingStatus.setText(QCoreApplication.translate("UpdateDialog", u"\u66f4\u65b0\u3092\u78ba\u8a8d\u3057\u3066\u3044\u307e\u3059\u2026", None))
        self.labelCheckingVersionTitle.setText(QCoreApplication.translate("UpdateDialog", u"\u73fe\u5728\u306e\u30d0\u30fc\u30b8\u30e7\u30f3", None))
        self.buttonCloseChecking.setText(QCoreApplication.translate("UpdateDialog", u"\u9589\u3058\u308b", None))
        self.labelStatus.setText(QCoreApplication.translate("UpdateDialog", u"\u65b0\u3057\u3044\u30d0\u30fc\u30b8\u30e7\u30f3\u304c\u5229\u7528\u3067\u304d\u307e\u3059", None))
        self.labelCurrentVersionTitle.setText(QCoreApplication.translate("UpdateDialog", u"\u73fe\u5728\u306e\u30d0\u30fc\u30b8\u30e7\u30f3", None))
        self.labelLatestVersionTitle.setText(QCoreApplication.translate("UpdateDialog", u"\u6700\u65b0\u306e\u30d0\u30fc\u30b8\u30e7\u30f3", None))
        self.labelPublishedAtTitle.setText(QCoreApplication.translate("UpdateDialog", u"\u516c\u958b\u65e5", None))
        self.labelDownloadSizeTitle.setText(QCoreApplication.translate("UpdateDialog", u"\u30c0\u30a6\u30f3\u30ed\u30fc\u30c9\u5bb9\u91cf", None))
        self.labelReleaseNotesTitle.setText(QCoreApplication.translate("UpdateDialog", u"\u66f4\u65b0\u5185\u5bb9", None))
        self.buttonLater.setText(QCoreApplication.translate("UpdateDialog", u"\u3042\u3068\u3067", None))
        self.buttonDownload.setText(QCoreApplication.translate("UpdateDialog", u"\u30c0\u30a6\u30f3\u30ed\u30fc\u30c9", None))
        self.labelLatestStatus.setText(QCoreApplication.translate("UpdateDialog", u"\u6700\u65b0\u30d0\u30fc\u30b8\u30e7\u30f3\u3092\u4f7f\u7528\u3057\u3066\u3044\u307e\u3059", None))
        self.labelInstalledVersionTitle.setText(QCoreApplication.translate("UpdateDialog", u"\u73fe\u5728\u306e\u30d0\u30fc\u30b8\u30e7\u30f3", None))
        self.buttonCloseLatest.setText(QCoreApplication.translate("UpdateDialog", u"\u9589\u3058\u308b", None))
        self.labelErrorStatus.setText(QCoreApplication.translate("UpdateDialog", u"\u66f4\u65b0\u3092\u78ba\u8a8d\u3067\u304d\u307e\u305b\u3093\u3067\u3057\u305f", None))
        self.buttonCloseError.setText(QCoreApplication.translate("UpdateDialog", u"\u9589\u3058\u308b", None))
        self.buttonRetry.setText(QCoreApplication.translate("UpdateDialog", u"\u518d\u8a66\u884c", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_UpdateDialog
