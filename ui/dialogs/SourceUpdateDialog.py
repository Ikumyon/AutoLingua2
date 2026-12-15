# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SourceUpdateDialog.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QDialog, QHBoxLayout,
    QLabel, QListWidget, QListWidgetItem, QPlainTextEdit,
    QPushButton, QSizePolicy, QSpacerItem, QSplitter,
    QVBoxLayout, QWidget)

class Ui_SourceUpdateDialog(object):
    def setupUi(self, SourceUpdateDialog):
        if not SourceUpdateDialog.objectName():
            SourceUpdateDialog.setObjectName(u"SourceUpdateDialog")
        SourceUpdateDialog.resize(900, 600)
        SourceUpdateDialog.setMinimumSize(QSize(720, 480))
        self.layoutSourceUpdate = QVBoxLayout(SourceUpdateDialog)
        self.layoutSourceUpdate.setSpacing(12)
        self.layoutSourceUpdate.setObjectName(u"layoutSourceUpdate")
        self.labelProject = QLabel(SourceUpdateDialog)
        self.labelProject.setObjectName(u"labelProject")
        self.labelProject.setWordWrap(True)

        self.layoutSourceUpdate.addWidget(self.labelProject)

        self.labelDetectedAt = QLabel(SourceUpdateDialog)
        self.labelDetectedAt.setObjectName(u"labelDetectedAt")

        self.layoutSourceUpdate.addWidget(self.labelDetectedAt)

        self.layoutChangeFilters = QHBoxLayout()
        self.layoutChangeFilters.setObjectName(u"layoutChangeFilters")
        self.buttonFilterAll = QPushButton(SourceUpdateDialog)
        self.buttonFilterAll.setObjectName(u"buttonFilterAll")
        self.buttonFilterAll.setCheckable(True)
        self.buttonFilterAll.setChecked(True)
        self.buttonFilterAll.setAutoExclusive(True)
        self.buttonFilterAll.setAutoDefault(False)

        self.layoutChangeFilters.addWidget(self.buttonFilterAll)

        self.buttonFilterAdded = QPushButton(SourceUpdateDialog)
        self.buttonFilterAdded.setObjectName(u"buttonFilterAdded")
        self.buttonFilterAdded.setCheckable(True)
        self.buttonFilterAdded.setAutoExclusive(True)
        self.buttonFilterAdded.setAutoDefault(False)

        self.layoutChangeFilters.addWidget(self.buttonFilterAdded)

        self.buttonFilterModified = QPushButton(SourceUpdateDialog)
        self.buttonFilterModified.setObjectName(u"buttonFilterModified")
        self.buttonFilterModified.setCheckable(True)
        self.buttonFilterModified.setAutoExclusive(True)
        self.buttonFilterModified.setAutoDefault(False)

        self.layoutChangeFilters.addWidget(self.buttonFilterModified)

        self.buttonFilterDeleted = QPushButton(SourceUpdateDialog)
        self.buttonFilterDeleted.setObjectName(u"buttonFilterDeleted")
        self.buttonFilterDeleted.setCheckable(True)
        self.buttonFilterDeleted.setAutoExclusive(True)
        self.buttonFilterDeleted.setAutoDefault(False)

        self.layoutChangeFilters.addWidget(self.buttonFilterDeleted)

        self.spacerChangeFilters = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutChangeFilters.addItem(self.spacerChangeFilters)


        self.layoutSourceUpdate.addLayout(self.layoutChangeFilters)

        self.splitterChanges = QSplitter(SourceUpdateDialog)
        self.splitterChanges.setObjectName(u"splitterChanges")
        self.splitterChanges.setOrientation(Qt.Horizontal)
        self.splitterChanges.setChildrenCollapsible(False)
        self.widgetChangeList = QWidget(self.splitterChanges)
        self.widgetChangeList.setObjectName(u"widgetChangeList")
        self.widgetChangeList.setMinimumSize(QSize(200, 0))
        self.layoutChangeList = QVBoxLayout(self.widgetChangeList)
        self.layoutChangeList.setObjectName(u"layoutChangeList")
        self.layoutChangeList.setContentsMargins(0, 0, 0, 0)
        self.labelChangeListTitle = QLabel(self.widgetChangeList)
        self.labelChangeListTitle.setObjectName(u"labelChangeListTitle")

        self.layoutChangeList.addWidget(self.labelChangeListTitle)

        self.listChanges = QListWidget(self.widgetChangeList)
        self.listChanges.setObjectName(u"listChanges")
        self.listChanges.setSelectionMode(QAbstractItemView.SingleSelection)
        self.listChanges.setWordWrap(True)

        self.layoutChangeList.addWidget(self.listChanges)

        self.splitterChanges.addWidget(self.widgetChangeList)
        self.widgetChangeDetails = QWidget(self.splitterChanges)
        self.widgetChangeDetails.setObjectName(u"widgetChangeDetails")
        self.widgetChangeDetails.setMinimumSize(QSize(320, 0))
        self.layoutChangeDetails = QVBoxLayout(self.widgetChangeDetails)
        self.layoutChangeDetails.setObjectName(u"layoutChangeDetails")
        self.layoutChangeDetails.setContentsMargins(0, 0, 0, 0)
        self.labelChangeId = QLabel(self.widgetChangeDetails)
        self.labelChangeId.setObjectName(u"labelChangeId")
        self.labelChangeId.setWordWrap(True)
        self.labelChangeId.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.layoutChangeDetails.addWidget(self.labelChangeId)

        self.labelBeforeTitle = QLabel(self.widgetChangeDetails)
        self.labelBeforeTitle.setObjectName(u"labelBeforeTitle")

        self.layoutChangeDetails.addWidget(self.labelBeforeTitle)

        self.textBefore = QPlainTextEdit(self.widgetChangeDetails)
        self.textBefore.setObjectName(u"textBefore")
        self.textBefore.setReadOnly(True)

        self.layoutChangeDetails.addWidget(self.textBefore)

        self.labelAfterTitle = QLabel(self.widgetChangeDetails)
        self.labelAfterTitle.setObjectName(u"labelAfterTitle")

        self.layoutChangeDetails.addWidget(self.labelAfterTitle)

        self.textAfter = QPlainTextEdit(self.widgetChangeDetails)
        self.textAfter.setObjectName(u"textAfter")
        self.textAfter.setReadOnly(True)

        self.layoutChangeDetails.addWidget(self.textAfter)

        self.splitterChanges.addWidget(self.widgetChangeDetails)

        self.layoutSourceUpdate.addWidget(self.splitterChanges)

        self.layoutUpdateActions = QHBoxLayout()
        self.layoutUpdateActions.setObjectName(u"layoutUpdateActions")
        self.spacerUpdateActions = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutUpdateActions.addItem(self.spacerUpdateActions)

        self.buttonLater = QPushButton(SourceUpdateDialog)
        self.buttonLater.setObjectName(u"buttonLater")
        self.buttonLater.setAutoDefault(False)

        self.layoutUpdateActions.addWidget(self.buttonLater)

        self.buttonApply = QPushButton(SourceUpdateDialog)
        self.buttonApply.setObjectName(u"buttonApply")

        self.layoutUpdateActions.addWidget(self.buttonApply)


        self.layoutSourceUpdate.addLayout(self.layoutUpdateActions)

#if QT_CONFIG(shortcut)
        self.labelBeforeTitle.setBuddy(self.textBefore)
        self.labelAfterTitle.setBuddy(self.textAfter)
#endif // QT_CONFIG(shortcut)

        self.retranslateUi(SourceUpdateDialog)
        self.buttonLater.clicked.connect(SourceUpdateDialog.reject)

        self.buttonApply.setDefault(True)


        QMetaObject.connectSlotsByName(SourceUpdateDialog)
    # setupUi

    def retranslateUi(self, SourceUpdateDialog):
        SourceUpdateDialog.setWindowTitle(QCoreApplication.translate("SourceUpdateDialog", u"\u66f4\u65b0\u5185\u5bb9\u306e\u78ba\u8a8d", None))
        self.labelProject.setText("")
        self.labelDetectedAt.setText(QCoreApplication.translate("SourceUpdateDialog", u"\u691c\u51fa\u65e5\u6642\uff1a\u2014", None))
        self.buttonFilterAll.setText(QCoreApplication.translate("SourceUpdateDialog", u"\u3059\u3079\u3066", None))
        self.buttonFilterAdded.setText(QCoreApplication.translate("SourceUpdateDialog", u"\u8ffd\u52a0", None))
        self.buttonFilterModified.setText(QCoreApplication.translate("SourceUpdateDialog", u"\u5909\u66f4", None))
        self.buttonFilterDeleted.setText(QCoreApplication.translate("SourceUpdateDialog", u"\u524a\u9664", None))
        self.labelChangeListTitle.setText(QCoreApplication.translate("SourceUpdateDialog", u"\u66f4\u65b0\u3055\u308c\u305f\u539f\u6587", None))
        self.labelChangeId.setText(QCoreApplication.translate("SourceUpdateDialog", u"ID\uff1a\u2014", None))
        self.labelBeforeTitle.setText(QCoreApplication.translate("SourceUpdateDialog", u"\u5909\u66f4\u524d", None))
        self.labelAfterTitle.setText(QCoreApplication.translate("SourceUpdateDialog", u"\u5909\u66f4\u5f8c", None))
        self.buttonLater.setText(QCoreApplication.translate("SourceUpdateDialog", u"\u5f8c\u3067\u78ba\u8a8d", None))
        self.buttonApply.setText(QCoreApplication.translate("SourceUpdateDialog", u"\u66f4\u65b0\u3092\u53cd\u6620\u3059\u308b", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SourceUpdateDialog
