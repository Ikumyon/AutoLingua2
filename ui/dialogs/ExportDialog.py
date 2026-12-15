# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ExportDialog.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QComboBox,
    QDialog, QFormLayout, QGridLayout, QGroupBox,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QSplitter,
    QStackedWidget, QToolButton, QTreeView, QVBoxLayout,
    QWidget)

class Ui_ExportDialog(object):
    def setupUi(self, ExportDialog):
        if not ExportDialog.objectName():
            ExportDialog.setObjectName(u"ExportDialog")
        ExportDialog.resize(850, 650)
        ExportDialog.setMinimumSize(QSize(640, 480))
        self.actionEditExportAddress = QAction(ExportDialog)
        self.actionEditExportAddress.setObjectName(u"actionEditExportAddress")
        self.layoutMain = QVBoxLayout(ExportDialog)
        self.layoutMain.setObjectName(u"layoutMain")
        self.layoutNavigation = QHBoxLayout()
        self.layoutNavigation.setObjectName(u"layoutNavigation")
        self.buttonBack = QPushButton(ExportDialog)
        self.buttonBack.setObjectName(u"buttonBack")
        self.buttonBack.setAutoDefault(False)

        self.layoutNavigation.addWidget(self.buttonBack)

        self.buttonForward = QPushButton(ExportDialog)
        self.buttonForward.setObjectName(u"buttonForward")
        self.buttonForward.setAutoDefault(False)

        self.layoutNavigation.addWidget(self.buttonForward)

        self.buttonUp = QPushButton(ExportDialog)
        self.buttonUp.setObjectName(u"buttonUp")
        self.buttonUp.setAutoDefault(False)

        self.layoutNavigation.addWidget(self.buttonUp)

        self.labelLocation = QLabel(ExportDialog)
        self.labelLocation.setObjectName(u"labelLocation")

        self.layoutNavigation.addWidget(self.labelLocation)

        self.stackLocation = QStackedWidget(ExportDialog)
        self.stackLocation.setObjectName(u"stackLocation")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(1)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.stackLocation.sizePolicy().hasHeightForWidth())
        self.stackLocation.setSizePolicy(sizePolicy)
        self.stackLocation.setMinimumSize(QSize(120, 30))
        self.pageBreadcrumbs = QWidget()
        self.pageBreadcrumbs.setObjectName(u"pageBreadcrumbs")
        self.layoutBreadcrumbBar = QHBoxLayout(self.pageBreadcrumbs)
        self.layoutBreadcrumbBar.setSpacing(0)
        self.layoutBreadcrumbBar.setObjectName(u"layoutBreadcrumbBar")
        self.layoutBreadcrumbBar.setContentsMargins(0, 0, 0, 0)
        self.buttonAncestors = QToolButton(self.pageBreadcrumbs)
        self.buttonAncestors.setObjectName(u"buttonAncestors")
        self.buttonAncestors.setAutoRaise(True)

        self.layoutBreadcrumbBar.addWidget(self.buttonAncestors)

        self.layoutBreadcrumbs = QHBoxLayout()
        self.layoutBreadcrumbs.setSpacing(0)
        self.layoutBreadcrumbs.setObjectName(u"layoutBreadcrumbs")
        self.layoutBreadcrumbs.setContentsMargins(0, 0, 0, 0)

        self.layoutBreadcrumbBar.addLayout(self.layoutBreadcrumbs)

        self.buttonEditLocation = QPushButton(self.pageBreadcrumbs)
        self.buttonEditLocation.setObjectName(u"buttonEditLocation")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(1)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.buttonEditLocation.sizePolicy().hasHeightForWidth())
        self.buttonEditLocation.setSizePolicy(sizePolicy1)
        self.buttonEditLocation.setMinimumSize(QSize(24, 0))
        self.buttonEditLocation.setAutoDefault(False)
        self.buttonEditLocation.setFlat(True)

        self.layoutBreadcrumbBar.addWidget(self.buttonEditLocation)

        self.stackLocation.addWidget(self.pageBreadcrumbs)
        self.pageLocationInput = QWidget()
        self.pageLocationInput.setObjectName(u"pageLocationInput")
        self.layoutLocationInput = QHBoxLayout(self.pageLocationInput)
        self.layoutLocationInput.setObjectName(u"layoutLocationInput")
        self.layoutLocationInput.setContentsMargins(0, 0, 0, 0)
        self.editLocation = QLineEdit(self.pageLocationInput)
        self.editLocation.setObjectName(u"editLocation")

        self.layoutLocationInput.addWidget(self.editLocation)

        self.stackLocation.addWidget(self.pageLocationInput)

        self.layoutNavigation.addWidget(self.stackLocation)


        self.layoutMain.addLayout(self.layoutNavigation)

        self.layoutFolderTools = QHBoxLayout()
        self.layoutFolderTools.setObjectName(u"layoutFolderTools")
        self.buttonNewFolder = QPushButton(ExportDialog)
        self.buttonNewFolder.setObjectName(u"buttonNewFolder")
        self.buttonNewFolder.setAutoDefault(False)

        self.layoutFolderTools.addWidget(self.buttonNewFolder)

        self.spacerFolderTools = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutFolderTools.addItem(self.spacerFolderTools)


        self.layoutMain.addLayout(self.layoutFolderTools)

        self.splitterFolders = QSplitter(ExportDialog)
        self.splitterFolders.setObjectName(u"splitterFolders")
        self.splitterFolders.setOrientation(Qt.Orientation.Horizontal)
        self.treeNavigation = QTreeView(self.splitterFolders)
        self.treeNavigation.setObjectName(u"treeNavigation")
        self.treeNavigation.setMinimumSize(QSize(160, 180))
        self.treeNavigation.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.treeNavigation.setHeaderHidden(True)
        self.splitterFolders.addWidget(self.treeNavigation)
        self.treeFolders = QTreeView(self.splitterFolders)
        self.treeFolders.setObjectName(u"treeFolders")
        self.treeFolders.setMinimumSize(QSize(350, 180))
        self.treeFolders.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.treeFolders.setRootIsDecorated(False)
        self.treeFolders.setItemsExpandable(False)
        self.treeFolders.setSortingEnabled(True)
        self.splitterFolders.addWidget(self.treeFolders)

        self.layoutMain.addWidget(self.splitterFolders)

        self.layoutOutput = QFormLayout()
        self.layoutOutput.setObjectName(u"layoutOutput")
        self.labelDestination = QLabel(ExportDialog)
        self.labelDestination.setObjectName(u"labelDestination")

        self.layoutOutput.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelDestination)

        self.editDestination = QLineEdit(ExportDialog)
        self.editDestination.setObjectName(u"editDestination")

        self.layoutOutput.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editDestination)

        self.labelFormat = QLabel(ExportDialog)
        self.labelFormat.setObjectName(u"labelFormat")

        self.layoutOutput.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelFormat)

        self.comboFormat = QComboBox(ExportDialog)
        self.comboFormat.setObjectName(u"comboFormat")

        self.layoutOutput.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboFormat)

        self.filenameRow = QWidget(ExportDialog)
        self.filenameRow.setObjectName(u"filenameRow")
        self.layoutFileOutput = QFormLayout(self.filenameRow)
        self.layoutFileOutput.setObjectName(u"layoutFileOutput")
        self.layoutFileOutput.setContentsMargins(0, 0, 0, 0)
        self.labelFilename = QLabel(self.filenameRow)
        self.labelFilename.setObjectName(u"labelFilename")

        self.layoutFileOutput.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelFilename)

        self.editFilename = QLineEdit(self.filenameRow)
        self.editFilename.setObjectName(u"editFilename")

        self.layoutFileOutput.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editFilename)

        self.labelFileType = QLabel(self.filenameRow)
        self.labelFileType.setObjectName(u"labelFileType")

        self.layoutFileOutput.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelFileType)

        self.comboFileFormat = QComboBox(self.filenameRow)
        self.comboFileFormat.setObjectName(u"comboFileFormat")

        self.layoutFileOutput.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboFileFormat)


        self.layoutOutput.setWidget(2, QFormLayout.ItemRole.SpanningRole, self.filenameRow)


        self.layoutMain.addLayout(self.layoutOutput)

        self.sectionTranslationStates = QWidget(ExportDialog)
        self.sectionTranslationStates.setObjectName(u"sectionTranslationStates")
        self.layoutTranslationStatesSection = QVBoxLayout(self.sectionTranslationStates)
        self.layoutTranslationStatesSection.setObjectName(u"layoutTranslationStatesSection")
        self.layoutTranslationStatesSection.setContentsMargins(0, 0, 0, 0)
        self.buttonTranslationStates = QToolButton(self.sectionTranslationStates)
        self.buttonTranslationStates.setObjectName(u"buttonTranslationStates")
        self.buttonTranslationStates.setCheckable(True)
        self.buttonTranslationStates.setChecked(True)
        self.buttonTranslationStates.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
        self.buttonTranslationStates.setArrowType(Qt.ArrowType.DownArrow)

        self.layoutTranslationStatesSection.addWidget(self.buttonTranslationStates)

        self.widgetTranslationStates = QWidget(self.sectionTranslationStates)
        self.widgetTranslationStates.setObjectName(u"widgetTranslationStates")
        self.layoutTranslationStates = QGridLayout(self.widgetTranslationStates)
        self.layoutTranslationStates.setObjectName(u"layoutTranslationStates")
        self.layoutTranslationStates.setContentsMargins(0, 0, 0, 0)
        self.checkState_untranslated = QCheckBox(self.widgetTranslationStates)
        self.checkState_untranslated.setObjectName(u"checkState_untranslated")
        self.checkState_untranslated.setChecked(False)

        self.layoutTranslationStates.addWidget(self.checkState_untranslated, 0, 0, 1, 1)

        self.checkState_ai_translated = QCheckBox(self.widgetTranslationStates)
        self.checkState_ai_translated.setObjectName(u"checkState_ai_translated")
        self.checkState_ai_translated.setChecked(True)

        self.layoutTranslationStates.addWidget(self.checkState_ai_translated, 1, 0, 1, 1)

        self.checkState_human_translated = QCheckBox(self.widgetTranslationStates)
        self.checkState_human_translated.setObjectName(u"checkState_human_translated")
        self.checkState_human_translated.setChecked(True)

        self.layoutTranslationStates.addWidget(self.checkState_human_translated, 1, 1, 1, 1)

        self.checkState_ai_reviewed = QCheckBox(self.widgetTranslationStates)
        self.checkState_ai_reviewed.setObjectName(u"checkState_ai_reviewed")
        self.checkState_ai_reviewed.setChecked(True)

        self.layoutTranslationStates.addWidget(self.checkState_ai_reviewed, 2, 0, 1, 1)

        self.checkState_human_reviewed = QCheckBox(self.widgetTranslationStates)
        self.checkState_human_reviewed.setObjectName(u"checkState_human_reviewed")
        self.checkState_human_reviewed.setChecked(True)

        self.layoutTranslationStates.addWidget(self.checkState_human_reviewed, 2, 1, 1, 1)

        self.checkState_review_issues = QCheckBox(self.widgetTranslationStates)
        self.checkState_review_issues.setObjectName(u"checkState_review_issues")
        self.checkState_review_issues.setChecked(False)

        self.layoutTranslationStates.addWidget(self.checkState_review_issues, 3, 0, 1, 1)

        self.checkState_translation_error = QCheckBox(self.widgetTranslationStates)
        self.checkState_translation_error.setObjectName(u"checkState_translation_error")
        self.checkState_translation_error.setChecked(False)

        self.layoutTranslationStates.addWidget(self.checkState_translation_error, 4, 0, 1, 1)

        self.checkState_review_error = QCheckBox(self.widgetTranslationStates)
        self.checkState_review_error.setObjectName(u"checkState_review_error")
        self.checkState_review_error.setChecked(False)

        self.layoutTranslationStates.addWidget(self.checkState_review_error, 4, 1, 1, 1)

        self.checkState_doubtful = QCheckBox(self.widgetTranslationStates)
        self.checkState_doubtful.setObjectName(u"checkState_doubtful")
        self.checkState_doubtful.setChecked(False)

        self.layoutTranslationStates.addWidget(self.checkState_doubtful, 5, 0, 1, 1)

        self.checkState_locked = QCheckBox(self.widgetTranslationStates)
        self.checkState_locked.setObjectName(u"checkState_locked")
        self.checkState_locked.setChecked(True)

        self.layoutTranslationStates.addWidget(self.checkState_locked, 6, 0, 1, 1)

        self.checkState_hidden = QCheckBox(self.widgetTranslationStates)
        self.checkState_hidden.setObjectName(u"checkState_hidden")
        self.checkState_hidden.setChecked(False)

        self.layoutTranslationStates.addWidget(self.checkState_hidden, 6, 1, 1, 1)


        self.layoutTranslationStatesSection.addWidget(self.widgetTranslationStates)


        self.layoutMain.addWidget(self.sectionTranslationStates)

        self.sectionSettings = QWidget(ExportDialog)
        self.sectionSettings.setObjectName(u"sectionSettings")
        self.layoutSettingsSection = QVBoxLayout(self.sectionSettings)
        self.layoutSettingsSection.setObjectName(u"layoutSettingsSection")
        self.layoutSettingsSection.setContentsMargins(0, 0, 0, 0)
        self.buttonSettings = QToolButton(self.sectionSettings)
        self.buttonSettings.setObjectName(u"buttonSettings")
        self.buttonSettings.setCheckable(True)
        self.buttonSettings.setChecked(True)
        self.buttonSettings.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
        self.buttonSettings.setArrowType(Qt.ArrowType.DownArrow)

        self.layoutSettingsSection.addWidget(self.buttonSettings)

        self.groupSettings = QGroupBox(self.sectionSettings)
        self.groupSettings.setObjectName(u"groupSettings")
        self.groupSettings.setFlat(True)
        self.layoutSettings = QVBoxLayout(self.groupSettings)
        self.layoutSettings.setObjectName(u"layoutSettings")

        self.layoutSettingsSection.addWidget(self.groupSettings)


        self.layoutMain.addWidget(self.sectionSettings)

        self.layoutButtons = QHBoxLayout()
        self.layoutButtons.setObjectName(u"layoutButtons")
        self.buttonGuideExport = QPushButton(ExportDialog)
        self.buttonGuideExport.setObjectName(u"buttonGuideExport")
        self.buttonGuideExport.setAutoDefault(False)

        self.layoutButtons.addWidget(self.buttonGuideExport)

        self.spacerButtons = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutButtons.addItem(self.spacerButtons)

        self.buttonExport = QPushButton(ExportDialog)
        self.buttonExport.setObjectName(u"buttonExport")

        self.layoutButtons.addWidget(self.buttonExport)

        self.buttonCancel = QPushButton(ExportDialog)
        self.buttonCancel.setObjectName(u"buttonCancel")
        self.buttonCancel.setAutoDefault(False)

        self.layoutButtons.addWidget(self.buttonCancel)


        self.layoutMain.addLayout(self.layoutButtons)

        self.layoutMain.setStretch(2, 1)
        QWidget.setTabOrder(self.editLocation, self.treeNavigation)
        QWidget.setTabOrder(self.treeNavigation, self.treeFolders)
        QWidget.setTabOrder(self.treeFolders, self.editDestination)
        QWidget.setTabOrder(self.editDestination, self.comboFormat)
        QWidget.setTabOrder(self.comboFormat, self.buttonExport)
        QWidget.setTabOrder(self.buttonExport, self.buttonCancel)

        self.retranslateUi(ExportDialog)
        self.buttonCancel.clicked.connect(ExportDialog.reject)

        self.buttonExport.setDefault(True)


        QMetaObject.connectSlotsByName(ExportDialog)
    # setupUi

    def retranslateUi(self, ExportDialog):
        ExportDialog.setWindowTitle(QCoreApplication.translate("ExportDialog", u"\u8a33\u6587\u3092\u51fa\u529b", None))
#if QT_CONFIG(tooltip)
        self.buttonBack.setToolTip(QCoreApplication.translate("ExportDialog", u"\u623b\u308b", None))
#endif // QT_CONFIG(tooltip)
        self.buttonBack.setText(QCoreApplication.translate("ExportDialog", u"\u2190", None))
#if QT_CONFIG(tooltip)
        self.buttonForward.setToolTip(QCoreApplication.translate("ExportDialog", u"\u9032\u3080", None))
#endif // QT_CONFIG(tooltip)
        self.buttonForward.setText(QCoreApplication.translate("ExportDialog", u"\u2192", None))
#if QT_CONFIG(tooltip)
        self.buttonUp.setToolTip(QCoreApplication.translate("ExportDialog", u"\u4e0a\u306e\u30d5\u30a9\u30eb\u30c0\u3078", None))
#endif // QT_CONFIG(tooltip)
        self.buttonUp.setText(QCoreApplication.translate("ExportDialog", u"\u2191", None))
        self.labelLocation.setText(QCoreApplication.translate("ExportDialog", u"\u5834\u6240\uff1a", None))
#if QT_CONFIG(tooltip)
        self.buttonAncestors.setToolTip(QCoreApplication.translate("ExportDialog", u"\u7701\u7565\u3055\u308c\u305f\u968e\u5c64", None))
#endif // QT_CONFIG(tooltip)
        self.buttonAncestors.setText(QCoreApplication.translate("ExportDialog", u"\u2026", None))
#if QT_CONFIG(tooltip)
        self.buttonEditLocation.setToolTip(QCoreApplication.translate("ExportDialog", u"\u30d1\u30b9\u3092\u5165\u529b", None))
#endif // QT_CONFIG(tooltip)
        self.buttonEditLocation.setText("")
        self.buttonNewFolder.setText(QCoreApplication.translate("ExportDialog", u"\u65b0\u3057\u3044\u30d5\u30a9\u30eb\u30c0", None))
        self.labelDestination.setText(QCoreApplication.translate("ExportDialog", u"\u51fa\u529b\u5148\u30d5\u30a9\u30eb\u30c0\uff1a", None))
        self.labelFormat.setText(QCoreApplication.translate("ExportDialog", u"\u51fa\u529b\u65b9\u5f0f\uff1a", None))
        self.labelFilename.setText(QCoreApplication.translate("ExportDialog", u"\u30d5\u30a1\u30a4\u30eb\u540d\uff1a", None))
        self.labelFileType.setText(QCoreApplication.translate("ExportDialog", u"\u30d5\u30a1\u30a4\u30eb\u306e\u7a2e\u985e\uff1a", None))
        self.buttonTranslationStates.setText(QCoreApplication.translate("ExportDialog", u"\u8a33\u6587\u3092\u4f7f\u7528\u3059\u308b\u30b9\u30c6\u30fc\u30bf\u30b9", None))
        self.checkState_untranslated.setText(QCoreApplication.translate("ExportDialog", u"\u672a\u7ffb\u8a33", None))
        self.checkState_ai_translated.setText(QCoreApplication.translate("ExportDialog", u"AI\u306b\u3088\u308b\u7ffb\u8a33", None))
        self.checkState_human_translated.setText(QCoreApplication.translate("ExportDialog", u"\u4eba\u9593\u306b\u3088\u308b\u7ffb\u8a33", None))
        self.checkState_ai_reviewed.setText(QCoreApplication.translate("ExportDialog", u"AI\u306b\u3088\u308b\u6821\u95b2", None))
        self.checkState_human_reviewed.setText(QCoreApplication.translate("ExportDialog", u"\u4eba\u9593\u306b\u3088\u308b\u6821\u95b2", None))
        self.checkState_review_issues.setText(QCoreApplication.translate("ExportDialog", u"\u6821\u95b2\u6307\u6458\u3042\u308a", None))
        self.checkState_translation_error.setText(QCoreApplication.translate("ExportDialog", u"\u7ffb\u8a33\u30a8\u30e9\u30fc", None))
        self.checkState_review_error.setText(QCoreApplication.translate("ExportDialog", u"\u6821\u95b2\u30a8\u30e9\u30fc", None))
        self.checkState_doubtful.setText(QCoreApplication.translate("ExportDialog", u"\u7591\u554f\u3042\u308a", None))
        self.checkState_locked.setText(QCoreApplication.translate("ExportDialog", u"\u30ed\u30c3\u30af", None))
        self.checkState_hidden.setText(QCoreApplication.translate("ExportDialog", u"\u975e\u8868\u793a", None))
        self.buttonSettings.setText(QCoreApplication.translate("ExportDialog", u"\u51fa\u529b\u8a2d\u5b9a", None))
        self.groupSettings.setTitle("")
        self.buttonGuideExport.setText(QCoreApplication.translate("ExportDialog", u"\u9078\u629e\u5f62\u5f0f\u306e\u30ac\u30a4\u30c9", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideExport.setToolTip(QCoreApplication.translate("ExportDialog", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.buttonExport.setText(QCoreApplication.translate("ExportDialog", u"\u51fa\u529b", None))
        self.buttonCancel.setText(QCoreApplication.translate("ExportDialog", u"\u30ad\u30e3\u30f3\u30bb\u30eb", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_ExportDialog
