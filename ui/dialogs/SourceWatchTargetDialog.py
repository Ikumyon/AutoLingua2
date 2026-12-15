# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SourceWatchTargetDialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_SourceWatchTargetDialog(object):
    def setupUi(self, SourceWatchTargetDialog):
        if not SourceWatchTargetDialog.objectName():
            SourceWatchTargetDialog.setObjectName(u"SourceWatchTargetDialog")
        SourceWatchTargetDialog.resize(560, 360)
        SourceWatchTargetDialog.setMinimumSize(QSize(440, 0))
        self.layoutSourceWatchTarget = QVBoxLayout(SourceWatchTargetDialog)
        self.layoutSourceWatchTarget.setSpacing(12)
        self.layoutSourceWatchTarget.setObjectName(u"layoutSourceWatchTarget")
        self.layoutTargetName = QVBoxLayout()
        self.layoutTargetName.setObjectName(u"layoutTargetName")
        self.labelTargetName = QLabel(SourceWatchTargetDialog)
        self.labelTargetName.setObjectName(u"labelTargetName")

        self.layoutTargetName.addWidget(self.labelTargetName)

        self.editTargetName = QLineEdit(SourceWatchTargetDialog)
        self.editTargetName.setObjectName(u"editTargetName")

        self.layoutTargetName.addWidget(self.editTargetName)


        self.layoutSourceWatchTarget.addLayout(self.layoutTargetName)

        self.layoutSourceRoot = QVBoxLayout()
        self.layoutSourceRoot.setObjectName(u"layoutSourceRoot")
        self.labelSourceRoot = QLabel(SourceWatchTargetDialog)
        self.labelSourceRoot.setObjectName(u"labelSourceRoot")

        self.layoutSourceRoot.addWidget(self.labelSourceRoot)

        self.layoutSourceRootInput = QHBoxLayout()
        self.layoutSourceRootInput.setObjectName(u"layoutSourceRootInput")
        self.editSourceRoot = QLineEdit(SourceWatchTargetDialog)
        self.editSourceRoot.setObjectName(u"editSourceRoot")

        self.layoutSourceRootInput.addWidget(self.editSourceRoot)

        self.buttonBrowseSourceRoot = QPushButton(SourceWatchTargetDialog)
        self.buttonBrowseSourceRoot.setObjectName(u"buttonBrowseSourceRoot")
        self.buttonBrowseSourceRoot.setAutoDefault(False)

        self.layoutSourceRootInput.addWidget(self.buttonBrowseSourceRoot)


        self.layoutSourceRoot.addLayout(self.layoutSourceRootInput)


        self.layoutSourceWatchTarget.addLayout(self.layoutSourceRoot)

        self.groupNotification = QGroupBox(SourceWatchTargetDialog)
        self.groupNotification.setObjectName(u"groupNotification")
        self.layoutNotification = QVBoxLayout(self.groupNotification)
        self.layoutNotification.setObjectName(u"layoutNotification")
        self.layoutNotificationIcon = QHBoxLayout()
        self.layoutNotificationIcon.setObjectName(u"layoutNotificationIcon")
        self.labelNotificationIcon = QLabel(self.groupNotification)
        self.labelNotificationIcon.setObjectName(u"labelNotificationIcon")
        self.labelNotificationIcon.setMinimumSize(QSize(48, 48))
        self.labelNotificationIcon.setMaximumSize(QSize(48, 48))

        self.layoutNotificationIcon.addWidget(self.labelNotificationIcon)

        self.buttonNotificationIconChoose = QPushButton(self.groupNotification)
        self.buttonNotificationIconChoose.setObjectName(u"buttonNotificationIconChoose")
        self.buttonNotificationIconChoose.setAutoDefault(False)

        self.layoutNotificationIcon.addWidget(self.buttonNotificationIconChoose)

        self.buttonNotificationIconReset = QPushButton(self.groupNotification)
        self.buttonNotificationIconReset.setObjectName(u"buttonNotificationIconReset")
        self.buttonNotificationIconReset.setAutoDefault(False)

        self.layoutNotificationIcon.addWidget(self.buttonNotificationIconReset)


        self.layoutNotification.addLayout(self.layoutNotificationIcon)

        self.labelNotificationSound = QLabel(self.groupNotification)
        self.labelNotificationSound.setObjectName(u"labelNotificationSound")
        self.labelNotificationSound.setWordWrap(True)

        self.layoutNotification.addWidget(self.labelNotificationSound)

        self.layoutNotificationSound = QHBoxLayout()
        self.layoutNotificationSound.setObjectName(u"layoutNotificationSound")
        self.buttonNotificationSoundChoose = QPushButton(self.groupNotification)
        self.buttonNotificationSoundChoose.setObjectName(u"buttonNotificationSoundChoose")
        self.buttonNotificationSoundChoose.setAutoDefault(False)

        self.layoutNotificationSound.addWidget(self.buttonNotificationSoundChoose)

        self.buttonNotificationSoundPlay = QPushButton(self.groupNotification)
        self.buttonNotificationSoundPlay.setObjectName(u"buttonNotificationSoundPlay")
        self.buttonNotificationSoundPlay.setAutoDefault(False)

        self.layoutNotificationSound.addWidget(self.buttonNotificationSoundPlay)

        self.buttonNotificationSoundReset = QPushButton(self.groupNotification)
        self.buttonNotificationSoundReset.setObjectName(u"buttonNotificationSoundReset")
        self.buttonNotificationSoundReset.setAutoDefault(False)

        self.layoutNotificationSound.addWidget(self.buttonNotificationSoundReset)


        self.layoutNotification.addLayout(self.layoutNotificationSound)


        self.layoutSourceWatchTarget.addWidget(self.groupNotification)

        self.spacerTargetButtons = QSpacerItem(20, 12, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutSourceWatchTarget.addItem(self.spacerTargetButtons)

        self.layoutTargetButtons = QHBoxLayout()
        self.layoutTargetButtons.setObjectName(u"layoutTargetButtons")
        self.spacerTargetButtonsLeft = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutTargetButtons.addItem(self.spacerTargetButtonsLeft)

        self.buttonCancel = QPushButton(SourceWatchTargetDialog)
        self.buttonCancel.setObjectName(u"buttonCancel")
        self.buttonCancel.setAutoDefault(False)

        self.layoutTargetButtons.addWidget(self.buttonCancel)

        self.buttonSubmit = QPushButton(SourceWatchTargetDialog)
        self.buttonSubmit.setObjectName(u"buttonSubmit")

        self.layoutTargetButtons.addWidget(self.buttonSubmit)


        self.layoutSourceWatchTarget.addLayout(self.layoutTargetButtons)

#if QT_CONFIG(shortcut)
        self.labelTargetName.setBuddy(self.editTargetName)
        self.labelSourceRoot.setBuddy(self.editSourceRoot)
#endif // QT_CONFIG(shortcut)
        QWidget.setTabOrder(self.editTargetName, self.editSourceRoot)
        QWidget.setTabOrder(self.editSourceRoot, self.buttonBrowseSourceRoot)
        QWidget.setTabOrder(self.buttonBrowseSourceRoot, self.buttonCancel)
        QWidget.setTabOrder(self.buttonCancel, self.buttonSubmit)

        self.retranslateUi(SourceWatchTargetDialog)
        self.buttonCancel.clicked.connect(SourceWatchTargetDialog.reject)

        self.buttonSubmit.setDefault(True)


        QMetaObject.connectSlotsByName(SourceWatchTargetDialog)
    # setupUi

    def retranslateUi(self, SourceWatchTargetDialog):
        SourceWatchTargetDialog.setWindowTitle(QCoreApplication.translate("SourceWatchTargetDialog", u"\u76e3\u8996\u5bfe\u8c61\u3092\u8ffd\u52a0", None))
        self.labelTargetName.setText(QCoreApplication.translate("SourceWatchTargetDialog", u"\u540d\u524d", None))
        self.labelSourceRoot.setText(QCoreApplication.translate("SourceWatchTargetDialog", u"\u7ffb\u8a33\u5143\u30d5\u30a9\u30eb\u30c0", None))
        self.buttonBrowseSourceRoot.setText(QCoreApplication.translate("SourceWatchTargetDialog", u"\u53c2\u7167\u2026", None))
        self.groupNotification.setTitle(QCoreApplication.translate("SourceWatchTargetDialog", u"\u66f4\u65b0\u901a\u77e5", None))
        self.labelNotificationIcon.setText("")
        self.buttonNotificationIconChoose.setText(QCoreApplication.translate("SourceWatchTargetDialog", u"\u753b\u50cf\u3092\u5909\u66f4", None))
        self.buttonNotificationIconReset.setText(QCoreApplication.translate("SourceWatchTargetDialog", u"\u6a19\u6e96\u306b\u623b\u3059", None))
        self.labelNotificationSound.setText(QCoreApplication.translate("SourceWatchTargetDialog", u"\u901a\u77e5\u97f3\uff1a\u6a19\u6e96", None))
        self.buttonNotificationSoundChoose.setText(QCoreApplication.translate("SourceWatchTargetDialog", u"\u97f3\u3092\u5909\u66f4", None))
        self.buttonNotificationSoundPlay.setText(QCoreApplication.translate("SourceWatchTargetDialog", u"\u8a66\u8074", None))
        self.buttonNotificationSoundReset.setText(QCoreApplication.translate("SourceWatchTargetDialog", u"\u6a19\u6e96\u306b\u623b\u3059", None))
        self.buttonCancel.setText(QCoreApplication.translate("SourceWatchTargetDialog", u"\u30ad\u30e3\u30f3\u30bb\u30eb", None))
        self.buttonSubmit.setText(QCoreApplication.translate("SourceWatchTargetDialog", u"\u8ffd\u52a0", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SourceWatchTargetDialog
