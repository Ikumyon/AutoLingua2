# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MainWindow.ui'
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
    QDockWidget, QFormLayout, QFrame, QGroupBox,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QMainWindow, QMenu,
    QMenuBar, QPlainTextEdit, QProgressBar, QPushButton,
    QScrollArea, QSizePolicy, QSpacerItem, QSpinBox,
    QSplitter, QStackedWidget, QStatusBar, QTabWidget,
    QTableWidget, QTableWidgetItem, QToolButton, QVBoxLayout,
    QWidget)

from autolingua2.ui.components.chat_composer import (ChatComposer, ChatReferenceTable)
from autolingua2.ui.components.chat_web_view import ChatWebView
from autolingua2.ui.components.combo_menu_button import ComboMenuButton
from autolingua2.ui.components.drop_zone import DropZone
from autolingua2.ui.components.glossary_text_edit import GlossaryTextEdit
from autolingua2.ui.components.search_bar import SearchBar

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1440, 900)
        self.actionNewProject = QAction(MainWindow)
        self.actionNewProject.setObjectName(u"actionNewProject")
        self.actionExit = QAction(MainWindow)
        self.actionExit.setObjectName(u"actionExit")
        self.actionUndo = QAction(MainWindow)
        self.actionUndo.setObjectName(u"actionUndo")
        self.actionRedo = QAction(MainWindow)
        self.actionRedo.setObjectName(u"actionRedo")
        self.actionFind = QAction(MainWindow)
        self.actionFind.setObjectName(u"actionFind")
        self.actionTranslateAll = QAction(MainWindow)
        self.actionTranslateAll.setObjectName(u"actionTranslateAll")
        self.actionPauseTranslation = QAction(MainWindow)
        self.actionPauseTranslation.setObjectName(u"actionPauseTranslation")
        self.actionStopTranslation = QAction(MainWindow)
        self.actionStopTranslation.setObjectName(u"actionStopTranslation")
        self.actionTranslateSelected = QAction(MainWindow)
        self.actionTranslateSelected.setObjectName(u"actionTranslateSelected")
        self.actionTranslateUntranslated = QAction(MainWindow)
        self.actionTranslateUntranslated.setObjectName(u"actionTranslateUntranslated")
        self.actionBatchJobs = QAction(MainWindow)
        self.actionBatchJobs.setObjectName(u"actionBatchJobs")
        self.actionDashboardMode = QAction(MainWindow)
        self.actionDashboardMode.setObjectName(u"actionDashboardMode")
        self.actionDashboardMode.setCheckable(True)
        self.actionListMode = QAction(MainWindow)
        self.actionListMode.setObjectName(u"actionListMode")
        self.actionListMode.setCheckable(True)
        self.actionListMode.setChecked(True)
        self.actionFocusMode = QAction(MainWindow)
        self.actionFocusMode.setObjectName(u"actionFocusMode")
        self.actionFocusMode.setCheckable(True)
        self.actionFocusMode.setChecked(True)
        self.actionSettings = QAction(MainWindow)
        self.actionSettings.setObjectName(u"actionSettings")
        self.actionProblems = QAction(MainWindow)
        self.actionProblems.setObjectName(u"actionProblems")
        self.actionAbout = QAction(MainWindow)
        self.actionAbout.setObjectName(u"actionAbout")
        self.actionInitialSetup = QAction(MainWindow)
        self.actionInitialSetup.setObjectName(u"actionInitialSetup")
        self.actionToggleAiChat = QAction(MainWindow)
        self.actionToggleAiChat.setObjectName(u"actionToggleAiChat")
        self.actionToggleAiChat.setCheckable(True)
        self.actionToggleAiChat.setChecked(True)
        self.actionToggleAiPanel = QAction(MainWindow)
        self.actionToggleAiPanel.setObjectName(u"actionToggleAiPanel")
        self.actionToggleAiPanel.setCheckable(True)
        self.actionToggleAiPanel.setChecked(True)
        self.actionToggleGlossaryDock = QAction(MainWindow)
        self.actionToggleGlossaryDock.setObjectName(u"actionToggleGlossaryDock")
        self.actionToggleGlossaryDock.setCheckable(True)
        self.actionToggleGlossaryDock.setChecked(True)
        self.actionUserGuide = QAction(MainWindow)
        self.actionUserGuide.setObjectName(u"actionUserGuide")
        self.actionContextGuide = QAction(MainWindow)
        self.actionContextGuide.setObjectName(u"actionContextGuide")
#if QT_CONFIG(shortcut)
        self.actionContextGuide.setShortcut(u"F1")
#endif // QT_CONFIG(shortcut)
        self.actionChatGuide = QAction(MainWindow)
        self.actionChatGuide.setObjectName(u"actionChatGuide")
        self.centralWidget = QWidget(MainWindow)
        self.centralWidget.setObjectName(u"centralWidget")
        self.layoutRoot = QVBoxLayout(self.centralWidget)
        self.layoutRoot.setObjectName(u"layoutRoot")
        self.stackMain = QStackedWidget(self.centralWidget)
        self.stackMain.setObjectName(u"stackMain")
        self.pageNewProject = QWidget()
        self.pageNewProject.setObjectName(u"pageNewProject")
        self.layoutNewProjectPage = QVBoxLayout(self.pageNewProject)
        self.layoutNewProjectPage.setObjectName(u"layoutNewProjectPage")
        self.layoutNewProjectPage.setContentsMargins(0, 0, 0, 0)
        self.layoutColumns = QHBoxLayout()
        self.layoutColumns.setObjectName(u"layoutColumns")
        self.layoutColumns.setContentsMargins(0, -1, -1, -1)
        self.cardNewProject = QFrame(self.pageNewProject)
        self.cardNewProject.setObjectName(u"cardNewProject")
        self.cardNewProject.setMinimumSize(QSize(530, 0))
        self.cardNewProject.setFrameShape(QFrame.Shape.StyledPanel)
        self.layoutCard = QVBoxLayout(self.cardNewProject)
        self.layoutCard.setSpacing(6)
        self.layoutCard.setObjectName(u"layoutCard")
        self.layoutCard.setContentsMargins(9, 9, 9, 9)
        self.layoutProjectGuideHeader = QHBoxLayout()
        self.layoutProjectGuideHeader.setObjectName(u"layoutProjectGuideHeader")
        self.labelTitleProject = QLabel(self.cardNewProject)
        self.labelTitleProject.setObjectName(u"labelTitleProject")
        self.labelTitleProject.setStyleSheet(u"font-size: 18px; font-weight: bold;")

        self.layoutProjectGuideHeader.addWidget(self.labelTitleProject)

        self.spacerProjectGuide = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutProjectGuideHeader.addItem(self.spacerProjectGuide)

        self.buttonGuideCreate = QPushButton(self.cardNewProject)
        self.buttonGuideCreate.setObjectName(u"buttonGuideCreate")
        self.buttonGuideCreate.setAutoDefault(False)
        self.buttonGuideCreate.setProperty(u"guidePage", u"first-translation")

        self.layoutProjectGuideHeader.addWidget(self.buttonGuideCreate)


        self.layoutCard.addLayout(self.layoutProjectGuideHeader)

        self.layoutProjectBody = QHBoxLayout()
        self.layoutProjectBody.setSpacing(6)
        self.layoutProjectBody.setObjectName(u"layoutProjectBody")
        self.layoutIconSection = QVBoxLayout()
        self.layoutIconSection.setSpacing(6)
        self.layoutIconSection.setObjectName(u"layoutIconSection")
        self.frameIconDrop = DropZone(self.cardNewProject)
        self.frameIconDrop.setObjectName(u"frameIconDrop")
        self.frameIconDrop.setMinimumSize(QSize(0, 84))
        self.labelIconPreview = QLabel(self.frameIconDrop)
        self.labelIconPreview.setObjectName(u"labelIconPreview")
        self.labelIconPreview.setStyleSheet(u"font-size: 11px; color: palette(placeholder-text);")
        self.labelIconPreview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.labelIconPreview.setWordWrap(True)

        self.layoutIconSection.addWidget(self.frameIconDrop)

        self.buttonProcessIcon = QPushButton(self.cardNewProject)
        self.buttonProcessIcon.setObjectName(u"buttonProcessIcon")
        self.buttonProcessIcon.setEnabled(False)

        self.layoutIconSection.addWidget(self.buttonProcessIcon)

        self.editIconPath = QLineEdit(self.cardNewProject)
        self.editIconPath.setObjectName(u"editIconPath")
        self.editIconPath.setStyleSheet(u"font-size: 11px;")
        self.editIconPath.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.editIconPath.setReadOnly(True)

        self.layoutIconSection.addWidget(self.editIconPath)

        self.spacerIconBottom = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutIconSection.addItem(self.spacerIconBottom)


        self.layoutProjectBody.addLayout(self.layoutIconSection)

        self.scrollAreaForm = QScrollArea(self.cardNewProject)
        self.scrollAreaForm.setObjectName(u"scrollAreaForm")
        self.scrollAreaForm.setMinimumSize(QSize(400, 0))
        self.scrollAreaForm.setStyleSheet(u"#scrollAreaForm, #scrollAreaForm > QWidget, #scrollAreaWidgetContentsForm { background: transparent; }")
        self.scrollAreaForm.setFrameShape(QFrame.Shape.NoFrame)
        self.scrollAreaForm.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scrollAreaForm.setWidgetResizable(True)
        self.scrollAreaWidgetContentsForm = QWidget()
        self.scrollAreaWidgetContentsForm.setObjectName(u"scrollAreaWidgetContentsForm")
        self.scrollAreaWidgetContentsForm.setGeometry(QRect(0, 0, 416, 728))
        self.scrollAreaWidgetContentsForm.setAutoFillBackground(False)
        self.layoutFormCol = QVBoxLayout(self.scrollAreaWidgetContentsForm)
        self.layoutFormCol.setObjectName(u"layoutFormCol")
        self.layoutFormCol.setContentsMargins(0, 0, 0, 0)
        self.layoutNameAndGame = QVBoxLayout()
        self.layoutNameAndGame.setSpacing(6)
        self.layoutNameAndGame.setObjectName(u"layoutNameAndGame")
        self.labelProjectName = QLabel(self.scrollAreaWidgetContentsForm)
        self.labelProjectName.setObjectName(u"labelProjectName")
        self.labelProjectName.setStyleSheet(u"font-weight: 600;")

        self.layoutNameAndGame.addWidget(self.labelProjectName)

        self.editProjectName = QLineEdit(self.scrollAreaWidgetContentsForm)
        self.editProjectName.setObjectName(u"editProjectName")
        self.editProjectName.setClearButtonEnabled(True)

        self.layoutNameAndGame.addWidget(self.editProjectName)

        self.labelGame = QLabel(self.scrollAreaWidgetContentsForm)
        self.labelGame.setObjectName(u"labelGame")
        self.labelGame.setStyleSheet(u"font-weight: 600;")

        self.layoutNameAndGame.addWidget(self.labelGame)

        self.comboGame = QComboBox(self.scrollAreaWidgetContentsForm)
        self.comboGame.setObjectName(u"comboGame")

        self.layoutNameAndGame.addWidget(self.comboGame)


        self.layoutFormCol.addLayout(self.layoutNameAndGame)

        self.layoutOutputSection = QVBoxLayout()
        self.layoutOutputSection.setSpacing(4)
        self.layoutOutputSection.setObjectName(u"layoutOutputSection")
        self.labelOutputPath = QLabel(self.scrollAreaWidgetContentsForm)
        self.labelOutputPath.setObjectName(u"labelOutputPath")
        self.labelOutputPath.setStyleSheet(u"font-weight: 600;")

        self.layoutOutputSection.addWidget(self.labelOutputPath)

        self.layoutOutputFolderInput = QHBoxLayout()
        self.layoutOutputFolderInput.setSpacing(6)
        self.layoutOutputFolderInput.setObjectName(u"layoutOutputFolderInput")
        self.editOutputPath = QLineEdit(self.scrollAreaWidgetContentsForm)
        self.editOutputPath.setObjectName(u"editOutputPath")
        self.editOutputPath.setClearButtonEnabled(True)

        self.layoutOutputFolderInput.addWidget(self.editOutputPath)

        self.buttonBrowseOutput = QPushButton(self.scrollAreaWidgetContentsForm)
        self.buttonBrowseOutput.setObjectName(u"buttonBrowseOutput")

        self.layoutOutputFolderInput.addWidget(self.buttonBrowseOutput)


        self.layoutOutputSection.addLayout(self.layoutOutputFolderInput)


        self.layoutFormCol.addLayout(self.layoutOutputSection)

        self.tabProjectInputs = QTabWidget(self.scrollAreaWidgetContentsForm)
        self.tabProjectInputs.setObjectName(u"tabProjectInputs")
        self.tabSource = QWidget()
        self.tabSource.setObjectName(u"tabSource")
        self.layoutTabSource = QVBoxLayout(self.tabSource)
        self.layoutTabSource.setSpacing(6)
        self.layoutTabSource.setObjectName(u"layoutTabSource")
        self.layoutSourceLanguages = QFormLayout()
        self.layoutSourceLanguages.setObjectName(u"layoutSourceLanguages")
        self.labelSourceSlot = QLabel(self.tabSource)
        self.labelSourceSlot.setObjectName(u"labelSourceSlot")

        self.layoutSourceLanguages.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelSourceSlot)

        self.comboSourceSlot = QComboBox(self.tabSource)
        self.comboSourceSlot.setObjectName(u"comboSourceSlot")

        self.layoutSourceLanguages.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboSourceSlot)

        self.labelSourceLanguage = QLabel(self.tabSource)
        self.labelSourceLanguage.setObjectName(u"labelSourceLanguage")

        self.layoutSourceLanguages.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelSourceLanguage)

        self.comboSourceLanguage = QComboBox(self.tabSource)
        self.comboSourceLanguage.setObjectName(u"comboSourceLanguage")

        self.layoutSourceLanguages.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboSourceLanguage)


        self.layoutTabSource.addLayout(self.layoutSourceLanguages)

        self.frameDropZone = DropZone(self.tabSource)
        self.frameDropZone.setObjectName(u"frameDropZone")

        self.layoutTabSource.addWidget(self.frameDropZone)

        self.layoutTargetSection = QVBoxLayout()
        self.layoutTargetSection.setSpacing(6)
        self.layoutTargetSection.setObjectName(u"layoutTargetSection")
        self.labelTargetPrompt = QLabel(self.tabSource)
        self.labelTargetPrompt.setObjectName(u"labelTargetPrompt")
        self.labelTargetPrompt.setStyleSheet(u"font-weight: 600;")

        self.layoutTargetSection.addWidget(self.labelTargetPrompt)

        self.listTargetItems = QListWidget(self.tabSource)
        self.listTargetItems.setObjectName(u"listTargetItems")
        self.listTargetItems.setMinimumSize(QSize(0, 110))
        self.listTargetItems.setStyleSheet(u"border: 1px solid palette(mid); border-radius: 4px; background-color: palette(base);")

        self.layoutTargetSection.addWidget(self.listTargetItems)


        self.layoutTabSource.addLayout(self.layoutTargetSection)

        self.tabProjectInputs.addTab(self.tabSource, "")
        self.tabInherit = QWidget()
        self.tabInherit.setObjectName(u"tabInherit")
        self.layoutTabInherit = QVBoxLayout(self.tabInherit)
        self.layoutTabInherit.setSpacing(6)
        self.layoutTabInherit.setObjectName(u"layoutTabInherit")
        self.layoutInheritSlot = QHBoxLayout()
        self.layoutInheritSlot.setObjectName(u"layoutInheritSlot")
        self.labelInheritSlot = QLabel(self.tabInherit)
        self.labelInheritSlot.setObjectName(u"labelInheritSlot")

        self.layoutInheritSlot.addWidget(self.labelInheritSlot)

        self.comboInheritSlot = QComboBox(self.tabInherit)
        self.comboInheritSlot.setObjectName(u"comboInheritSlot")

        self.layoutInheritSlot.addWidget(self.comboInheritSlot)


        self.layoutTabInherit.addLayout(self.layoutInheritSlot)

        self.layoutInheritLanguage = QHBoxLayout()
        self.layoutInheritLanguage.setObjectName(u"layoutInheritLanguage")
        self.labelInheritLanguage = QLabel(self.tabInherit)
        self.labelInheritLanguage.setObjectName(u"labelInheritLanguage")

        self.layoutInheritLanguage.addWidget(self.labelInheritLanguage)

        self.comboInheritLanguage = QComboBox(self.tabInherit)
        self.comboInheritLanguage.setObjectName(u"comboInheritLanguage")

        self.layoutInheritLanguage.addWidget(self.comboInheritLanguage)


        self.layoutTabInherit.addLayout(self.layoutInheritLanguage)

        self.labelEmbeddedTranslations = QLabel(self.tabInherit)
        self.labelEmbeddedTranslations.setObjectName(u"labelEmbeddedTranslations")
        self.labelEmbeddedTranslations.setWordWrap(True)

        self.layoutTabInherit.addWidget(self.labelEmbeddedTranslations)

        self.frameInheritDropZone = DropZone(self.tabInherit)
        self.frameInheritDropZone.setObjectName(u"frameInheritDropZone")
        self.labelInheritDropPrompt = QLabel(self.frameInheritDropZone)
        self.labelInheritDropPrompt.setObjectName(u"labelInheritDropPrompt")
        self.labelInheritDropPrompt.setStyleSheet(u"font-weight: bold; font-size: 12px;")
        self.labelInheritDropPrompt.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.layoutTabInherit.addWidget(self.frameInheritDropZone)

        self.layoutInheritSection = QVBoxLayout()
        self.layoutInheritSection.setSpacing(6)
        self.layoutInheritSection.setObjectName(u"layoutInheritSection")
        self.labelInheritPrompt = QLabel(self.tabInherit)
        self.labelInheritPrompt.setObjectName(u"labelInheritPrompt")
        self.labelInheritPrompt.setStyleSheet(u"font-weight: 600;")

        self.layoutInheritSection.addWidget(self.labelInheritPrompt)

        self.listInheritItems = QListWidget(self.tabInherit)
        self.listInheritItems.setObjectName(u"listInheritItems")
        self.listInheritItems.setMinimumSize(QSize(0, 110))
        self.listInheritItems.setStyleSheet(u"border: 1px solid palette(mid); border-radius: 4px; background-color: palette(base);")

        self.layoutInheritSection.addWidget(self.listInheritItems)


        self.layoutTabInherit.addLayout(self.layoutInheritSection)

        self.layoutInheritState = QHBoxLayout()
        self.layoutInheritState.setSpacing(8)
        self.layoutInheritState.setObjectName(u"layoutInheritState")
        self.labelInheritState = QLabel(self.tabInherit)
        self.labelInheritState.setObjectName(u"labelInheritState")
        self.labelInheritState.setStyleSheet(u"font-weight: 600;")

        self.layoutInheritState.addWidget(self.labelInheritState)

        self.comboInheritState = QComboBox(self.tabInherit)
        self.comboInheritState.setObjectName(u"comboInheritState")

        self.layoutInheritState.addWidget(self.comboInheritState)


        self.layoutTabInherit.addLayout(self.layoutInheritState)

        self.tabProjectInputs.addTab(self.tabInherit, "")

        self.layoutFormCol.addWidget(self.tabProjectInputs)

        self.scrollAreaForm.setWidget(self.scrollAreaWidgetContentsForm)

        self.layoutProjectBody.addWidget(self.scrollAreaForm)

        self.layoutProjectBody.setStretch(0, 1)
        self.layoutProjectBody.setStretch(1, 3)

        self.layoutCard.addLayout(self.layoutProjectBody)

        self.labelCreateProjectHint = QLabel(self.cardNewProject)
        self.labelCreateProjectHint.setObjectName(u"labelCreateProjectHint")
        self.labelCreateProjectHint.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.labelCreateProjectHint.setWordWrap(True)

        self.layoutCard.addWidget(self.labelCreateProjectHint)

        self.buttonCreateProject = QPushButton(self.cardNewProject)
        self.buttonCreateProject.setObjectName(u"buttonCreateProject")
        self.buttonCreateProject.setMinimumSize(QSize(0, 38))

        self.layoutCard.addWidget(self.buttonCreateProject)


        self.layoutColumns.addWidget(self.cardNewProject)

        self.cardRecentProjects = QFrame(self.pageNewProject)
        self.cardRecentProjects.setObjectName(u"cardRecentProjects")
        self.cardRecentProjects.setMinimumSize(QSize(320, 0))
        self.cardRecentProjects.setFrameShape(QFrame.Shape.StyledPanel)
        self.layoutRecent = QVBoxLayout(self.cardRecentProjects)
        self.layoutRecent.setSpacing(10)
        self.layoutRecent.setObjectName(u"layoutRecent")
        self.layoutRecent.setContentsMargins(18, 18, 18, 18)
        self.labelTitleRecent = QLabel(self.cardRecentProjects)
        self.labelTitleRecent.setObjectName(u"labelTitleRecent")
        self.labelTitleRecent.setStyleSheet(u"font-size: 18px; font-weight: bold;")

        self.layoutRecent.addWidget(self.labelTitleRecent)

        self.labelSubtitleRecent = QLabel(self.cardRecentProjects)
        self.labelSubtitleRecent.setObjectName(u"labelSubtitleRecent")
        self.labelSubtitleRecent.setStyleSheet(u"color: palette(placeholder-text); font-size: 11px;")

        self.layoutRecent.addWidget(self.labelSubtitleRecent)

        self.listRecentProjects = QListWidget(self.cardRecentProjects)
        self.listRecentProjects.setObjectName(u"listRecentProjects")
        self.listRecentProjects.setStyleSheet(u"border: 1px solid palette(mid); border-radius: 4px; background-color: palette(base);")

        self.layoutRecent.addWidget(self.listRecentProjects)


        self.layoutColumns.addWidget(self.cardRecentProjects)

        self.layoutColumns.setStretch(0, 1)
        self.layoutColumns.setStretch(1, 1)

        self.layoutNewProjectPage.addLayout(self.layoutColumns)

        self.stackMain.addWidget(self.pageNewProject)
        self.pageWorkspace = QWidget()
        self.pageWorkspace.setObjectName(u"pageWorkspace")
        self.layoutWorkspace = QVBoxLayout(self.pageWorkspace)
        self.layoutWorkspace.setObjectName(u"layoutWorkspace")
        self.layoutWorkspace.setContentsMargins(0, 0, 0, 0)
        self.layoutWorkspaceHeader = QHBoxLayout()
        self.layoutWorkspaceHeader.setObjectName(u"layoutWorkspaceHeader")
        self.frameSegmentMode = QFrame(self.pageWorkspace)
        self.frameSegmentMode.setObjectName(u"frameSegmentMode")
        self.frameSegmentMode.setStyleSheet(u"QFrame#frameSegmentMode {\n"
"    background-color: palette(alternate-base);\n"
"    border: 1px solid palette(mid);\n"
"    border-radius: 6px;\n"
"}\n"
"QFrame#frameSegmentMode QToolButton {\n"
"    background-color: transparent;\n"
"    color: palette(text);\n"
"    border: none;\n"
"    border-radius: 4px;\n"
"    padding: 3px 12px;\n"
"    font-weight: 500;\n"
"}\n"
"QFrame#frameSegmentMode QToolButton:hover:!checked {\n"
"    color: palette(highlight);\n"
"}\n"
"QFrame#frameSegmentMode QToolButton:checked {\n"
"    background-color: transparent;\n"
"    color: palette(highlighted-text);\n"
"    font-weight: bold;\n"
"}")
        self.layoutSegmentMode = QHBoxLayout(self.frameSegmentMode)
        self.layoutSegmentMode.setSpacing(2)
        self.layoutSegmentMode.setObjectName(u"layoutSegmentMode")
        self.layoutSegmentMode.setContentsMargins(2, 2, 2, 2)
        self.buttonDashboardMode = QToolButton(self.frameSegmentMode)
        self.buttonDashboardMode.setObjectName(u"buttonDashboardMode")
        self.buttonDashboardMode.setCheckable(True)

        self.layoutSegmentMode.addWidget(self.buttonDashboardMode)

        self.buttonListMode = QToolButton(self.frameSegmentMode)
        self.buttonListMode.setObjectName(u"buttonListMode")
        self.buttonListMode.setCheckable(True)
        self.buttonListMode.setChecked(True)

        self.layoutSegmentMode.addWidget(self.buttonListMode)

        self.buttonFocusMode = QToolButton(self.frameSegmentMode)
        self.buttonFocusMode.setObjectName(u"buttonFocusMode")
        self.buttonFocusMode.setCheckable(True)

        self.layoutSegmentMode.addWidget(self.buttonFocusMode)


        self.layoutWorkspaceHeader.addWidget(self.frameSegmentMode)

        self.spacerWorkspaceHeader = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutWorkspaceHeader.addItem(self.spacerWorkspaceHeader)

        self.checkProjectNotification = QCheckBox(self.pageWorkspace)
        self.checkProjectNotification.setObjectName(u"checkProjectNotification")

        self.layoutWorkspaceHeader.addWidget(self.checkProjectNotification)

        self.buttonGuideWorkspace = QPushButton(self.pageWorkspace)
        self.buttonGuideWorkspace.setObjectName(u"buttonGuideWorkspace")
        self.buttonGuideWorkspace.setAutoDefault(False)

        self.layoutWorkspaceHeader.addWidget(self.buttonGuideWorkspace)

        self.buttonProjectNotificationSettings = QToolButton(self.pageWorkspace)
        self.buttonProjectNotificationSettings.setObjectName(u"buttonProjectNotificationSettings")

        self.layoutWorkspaceHeader.addWidget(self.buttonProjectNotificationSettings)

        self.buttonProjectSourceUpdate = QPushButton(self.pageWorkspace)
        self.buttonProjectSourceUpdate.setObjectName(u"buttonProjectSourceUpdate")
        self.buttonProjectSourceUpdate.setVisible(False)

        self.layoutWorkspaceHeader.addWidget(self.buttonProjectSourceUpdate)


        self.layoutWorkspace.addLayout(self.layoutWorkspaceHeader)

        self.stackWorkspaceControls = QStackedWidget(self.pageWorkspace)
        self.stackWorkspaceControls.setObjectName(u"stackWorkspaceControls")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.stackWorkspaceControls.sizePolicy().hasHeightForWidth())
        self.stackWorkspaceControls.setSizePolicy(sizePolicy)
        self.pageControlsDashboard = QWidget()
        self.pageControlsDashboard.setObjectName(u"pageControlsDashboard")
        self.layoutControlsDashboard = QVBoxLayout(self.pageControlsDashboard)
        self.layoutControlsDashboard.setObjectName(u"layoutControlsDashboard")
        self.layoutControlsDashboard.setContentsMargins(0, 0, 0, 0)
        self.stackWorkspaceControls.addWidget(self.pageControlsDashboard)
        self.pageControlsTranslation = QWidget()
        self.pageControlsTranslation.setObjectName(u"pageControlsTranslation")
        self.layoutControlsTranslation = QVBoxLayout(self.pageControlsTranslation)
        self.layoutControlsTranslation.setSpacing(6)
        self.layoutControlsTranslation.setObjectName(u"layoutControlsTranslation")
        self.layoutControlsTranslation.setContentsMargins(0, 0, 0, 0)
        self.layoutTranslationControl = QHBoxLayout()
        self.layoutTranslationControl.setSpacing(10)
        self.layoutTranslationControl.setObjectName(u"layoutTranslationControl")
        self.labelSourceLangTitle = QLabel(self.pageControlsTranslation)
        self.labelSourceLangTitle.setObjectName(u"labelSourceLangTitle")
        self.labelSourceLangTitle.setStyleSheet(u"font-weight: 600;")

        self.layoutTranslationControl.addWidget(self.labelSourceLangTitle)

        self.labelSourceLanguageWork = QLabel(self.pageControlsTranslation)
        self.labelSourceLanguageWork.setObjectName(u"labelSourceLanguageWork")

        self.layoutTranslationControl.addWidget(self.labelSourceLanguageWork)

        self.labelLangArrow = QLabel(self.pageControlsTranslation)
        self.labelLangArrow.setObjectName(u"labelLangArrow")

        self.layoutTranslationControl.addWidget(self.labelLangArrow)

        self.labelTargetLanguage = QLabel(self.pageControlsTranslation)
        self.labelTargetLanguage.setObjectName(u"labelTargetLanguage")
        self.labelTargetLanguage.setStyleSheet(u"font-weight: 600;")

        self.layoutTranslationControl.addWidget(self.labelTargetLanguage)

        self.comboTargetLanguage = QComboBox(self.pageControlsTranslation)
        self.comboTargetLanguage.setObjectName(u"comboTargetLanguage")
        self.comboTargetLanguage.setEditable(False)

        self.layoutTranslationControl.addWidget(self.comboTargetLanguage)

        self.buttonAddLanguage = QPushButton(self.pageControlsTranslation)
        self.buttonAddLanguage.setObjectName(u"buttonAddLanguage")

        self.layoutTranslationControl.addWidget(self.buttonAddLanguage)

        self.labelTargetSlot = QLabel(self.pageControlsTranslation)
        self.labelTargetSlot.setObjectName(u"labelTargetSlot")
        self.labelTargetSlot.setStyleSheet(u"font-weight: 600;")

        self.layoutTranslationControl.addWidget(self.labelTargetSlot)

        self.comboTargetSlot = QComboBox(self.pageControlsTranslation)
        self.comboTargetSlot.setObjectName(u"comboTargetSlot")

        self.layoutTranslationControl.addWidget(self.comboTargetSlot)

        self.spacerTranslationControl = QSpacerItem(20, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutTranslationControl.addItem(self.spacerTranslationControl)

        self.buttonTranslateAll = QToolButton(self.pageControlsTranslation)
        self.buttonTranslateAll.setObjectName(u"buttonTranslateAll")
        self.buttonTranslateAll.setStyleSheet(u"font-weight: bold; padding: 4px 14px;")
        self.buttonTranslateAll.setPopupMode(QToolButton.MenuButtonPopup)
        self.buttonTranslateAll.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)

        self.layoutTranslationControl.addWidget(self.buttonTranslateAll)


        self.layoutControlsTranslation.addLayout(self.layoutTranslationControl)

        self.layoutTopBar = QHBoxLayout()
        self.layoutTopBar.setSpacing(6)
        self.layoutTopBar.setObjectName(u"layoutTopBar")
        self.searchBar = SearchBar(self.pageControlsTranslation)
        self.searchBar.setObjectName(u"searchBar")

        self.layoutTopBar.addWidget(self.searchBar)

        self.comboStatusFilter = QComboBox(self.pageControlsTranslation)
        self.comboStatusFilter.setObjectName(u"comboStatusFilter")

        self.layoutTopBar.addWidget(self.comboStatusFilter)

        self.buttonDisplaySettings = QToolButton(self.pageControlsTranslation)
        self.buttonDisplaySettings.setObjectName(u"buttonDisplaySettings")

        self.layoutTopBar.addWidget(self.buttonDisplaySettings)


        self.layoutControlsTranslation.addLayout(self.layoutTopBar)

        self.replacePanel = QWidget(self.pageControlsTranslation)
        self.replacePanel.setObjectName(u"replacePanel")
        self.layoutReplacePanel = QVBoxLayout(self.replacePanel)
        self.layoutReplacePanel.setObjectName(u"layoutReplacePanel")
        self.layoutReplacePanel.setContentsMargins(0, 0, 0, 0)
        self.layoutReplaceField = QHBoxLayout()
        self.layoutReplaceField.setObjectName(u"layoutReplaceField")
        self.editReplace = QLineEdit(self.replacePanel)
        self.editReplace.setObjectName(u"editReplace")
        self.editReplace.setClearButtonEnabled(True)

        self.layoutReplaceField.addWidget(self.editReplace)

        self.buttonReplace = QPushButton(self.replacePanel)
        self.buttonReplace.setObjectName(u"buttonReplace")

        self.layoutReplaceField.addWidget(self.buttonReplace)

        self.buttonReplaceAll = QPushButton(self.replacePanel)
        self.buttonReplaceAll.setObjectName(u"buttonReplaceAll")

        self.layoutReplaceField.addWidget(self.buttonReplaceAll)


        self.layoutReplacePanel.addLayout(self.layoutReplaceField)

        self.labelReplaceTarget = QLabel(self.replacePanel)
        self.labelReplaceTarget.setObjectName(u"labelReplaceTarget")

        self.layoutReplacePanel.addWidget(self.labelReplaceTarget)


        self.layoutControlsTranslation.addWidget(self.replacePanel)

        self.labelSearchResult = QLabel(self.pageControlsTranslation)
        self.labelSearchResult.setObjectName(u"labelSearchResult")
        self.labelSearchResult.setWordWrap(True)

        self.layoutControlsTranslation.addWidget(self.labelSearchResult)

        self.stackWorkspaceControls.addWidget(self.pageControlsTranslation)

        self.layoutWorkspace.addWidget(self.stackWorkspaceControls)

        self.stackTranslationView = QStackedWidget(self.pageWorkspace)
        self.stackTranslationView.setObjectName(u"stackTranslationView")
        self.pageDashboard = QWidget()
        self.pageDashboard.setObjectName(u"pageDashboard")
        self.layoutDashboardPage = QVBoxLayout(self.pageDashboard)
        self.layoutDashboardPage.setObjectName(u"layoutDashboardPage")
        self.layoutDashboardPage.setContentsMargins(0, 0, 0, 0)
        self.scrollAreaDashboard = QScrollArea(self.pageDashboard)
        self.scrollAreaDashboard.setObjectName(u"scrollAreaDashboard")
        self.scrollAreaDashboard.setFrameShape(QFrame.Shape.NoFrame)
        self.scrollAreaDashboard.setWidgetResizable(True)
        self.widgetDashboardContent = QWidget()
        self.widgetDashboardContent.setObjectName(u"widgetDashboardContent")
        self.widgetDashboardContent.setGeometry(QRect(0, 0, 900, 850))
        self.layoutDashboardContent = QVBoxLayout(self.widgetDashboardContent)
        self.layoutDashboardContent.setSpacing(16)
        self.layoutDashboardContent.setObjectName(u"layoutDashboardContent")
        self.layoutDashboardContent.setContentsMargins(16, 16, 16, 16)
        self.groupDashboardProject = QGroupBox(self.widgetDashboardContent)
        self.groupDashboardProject.setObjectName(u"groupDashboardProject")
        self.layoutDashboardProject = QVBoxLayout(self.groupDashboardProject)
        self.layoutDashboardProject.setObjectName(u"layoutDashboardProject")
        self.labelDashboardProjectName = QLabel(self.groupDashboardProject)
        self.labelDashboardProjectName.setObjectName(u"labelDashboardProjectName")
        self.labelDashboardProjectName.setStyleSheet(u"font-size: 18px; font-weight: 600;")
        self.labelDashboardProjectName.setWordWrap(True)

        self.layoutDashboardProject.addWidget(self.labelDashboardProjectName)

        self.layoutDashboardProjectStats = QHBoxLayout()
        self.layoutDashboardProjectStats.setObjectName(u"layoutDashboardProjectStats")
        self.labelDashboardSourceLanguage = QLabel(self.groupDashboardProject)
        self.labelDashboardSourceLanguage.setObjectName(u"labelDashboardSourceLanguage")

        self.layoutDashboardProjectStats.addWidget(self.labelDashboardSourceLanguage)

        self.labelDashboardFileCount = QLabel(self.groupDashboardProject)
        self.labelDashboardFileCount.setObjectName(u"labelDashboardFileCount")

        self.layoutDashboardProjectStats.addWidget(self.labelDashboardFileCount)

        self.labelDashboardSourceUnitCount = QLabel(self.groupDashboardProject)
        self.labelDashboardSourceUnitCount.setObjectName(u"labelDashboardSourceUnitCount")

        self.layoutDashboardProjectStats.addWidget(self.labelDashboardSourceUnitCount)

        self.spacerDashboardProjectStats = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutDashboardProjectStats.addItem(self.spacerDashboardProjectStats)


        self.layoutDashboardProject.addLayout(self.layoutDashboardProjectStats)


        self.layoutDashboardContent.addWidget(self.groupDashboardProject)

        self.groupDashboardWorkspaces = QGroupBox(self.widgetDashboardContent)
        self.groupDashboardWorkspaces.setObjectName(u"groupDashboardWorkspaces")
        self.layoutDashboardWorkspaces = QVBoxLayout(self.groupDashboardWorkspaces)
        self.layoutDashboardWorkspaces.setObjectName(u"layoutDashboardWorkspaces")
        self.layoutDashboardWorkspacesHeader = QHBoxLayout()
        self.layoutDashboardWorkspacesHeader.setObjectName(u"layoutDashboardWorkspacesHeader")
        self.labelDashboardWorkspaceHint = QLabel(self.groupDashboardWorkspaces)
        self.labelDashboardWorkspaceHint.setObjectName(u"labelDashboardWorkspaceHint")

        self.layoutDashboardWorkspacesHeader.addWidget(self.labelDashboardWorkspaceHint)

        self.spacerDashboardWorkspacesHeader = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutDashboardWorkspacesHeader.addItem(self.spacerDashboardWorkspacesHeader)

        self.buttonDashboardAddLanguage = QPushButton(self.groupDashboardWorkspaces)
        self.buttonDashboardAddLanguage.setObjectName(u"buttonDashboardAddLanguage")

        self.layoutDashboardWorkspacesHeader.addWidget(self.buttonDashboardAddLanguage)


        self.layoutDashboardWorkspaces.addLayout(self.layoutDashboardWorkspacesHeader)

        self.tableDashboardWorkspaces = QTableWidget(self.groupDashboardWorkspaces)
        if (self.tableDashboardWorkspaces.columnCount() < 5):
            self.tableDashboardWorkspaces.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableDashboardWorkspaces.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableDashboardWorkspaces.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableDashboardWorkspaces.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableDashboardWorkspaces.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableDashboardWorkspaces.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableDashboardWorkspaces.setObjectName(u"tableDashboardWorkspaces")
        self.tableDashboardWorkspaces.setMinimumSize(QSize(0, 170))
        self.tableDashboardWorkspaces.setMaximumSize(QSize(16777215, 230))
        self.tableDashboardWorkspaces.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tableDashboardWorkspaces.setAlternatingRowColors(True)
        self.tableDashboardWorkspaces.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tableDashboardWorkspaces.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableDashboardWorkspaces.setShowGrid(False)
        self.tableDashboardWorkspaces.setColumnCount(5)
        self.tableDashboardWorkspaces.horizontalHeader().setDefaultSectionSize(140)
        self.tableDashboardWorkspaces.horizontalHeader().setStretchLastSection(False)
        self.tableDashboardWorkspaces.verticalHeader().setVisible(False)
        self.tableDashboardWorkspaces.verticalHeader().setDefaultSectionSize(36)

        self.layoutDashboardWorkspaces.addWidget(self.tableDashboardWorkspaces)


        self.layoutDashboardContent.addWidget(self.groupDashboardWorkspaces)

        self.groupDashboardWorkspaceDetail = QGroupBox(self.widgetDashboardContent)
        self.groupDashboardWorkspaceDetail.setObjectName(u"groupDashboardWorkspaceDetail")
        self.layoutDashboardWorkspaceDetail = QVBoxLayout(self.groupDashboardWorkspaceDetail)
        self.layoutDashboardWorkspaceDetail.setObjectName(u"layoutDashboardWorkspaceDetail")
        self.layoutDashboardWorkspaceDetailHeader = QHBoxLayout()
        self.layoutDashboardWorkspaceDetailHeader.setObjectName(u"layoutDashboardWorkspaceDetailHeader")
        self.labelDashboardSelectedWorkspace = QLabel(self.groupDashboardWorkspaceDetail)
        self.labelDashboardSelectedWorkspace.setObjectName(u"labelDashboardSelectedWorkspace")
        self.labelDashboardSelectedWorkspace.setStyleSheet(u"font-size: 16px; font-weight: 600;")

        self.layoutDashboardWorkspaceDetailHeader.addWidget(self.labelDashboardSelectedWorkspace)

        self.spacerDashboardWorkspaceDetailHeader = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutDashboardWorkspaceDetailHeader.addItem(self.spacerDashboardWorkspaceDetailHeader)


        self.layoutDashboardWorkspaceDetail.addLayout(self.layoutDashboardWorkspaceDetailHeader)

        self.labelDashboardStatusTitle = QLabel(self.groupDashboardWorkspaceDetail)
        self.labelDashboardStatusTitle.setObjectName(u"labelDashboardStatusTitle")

        self.layoutDashboardWorkspaceDetail.addWidget(self.labelDashboardStatusTitle)

        self.layoutDashboardStatus = QHBoxLayout()
        self.layoutDashboardStatus.setSpacing(24)
        self.layoutDashboardStatus.setObjectName(u"layoutDashboardStatus")
        self.widgetDashboardStatusChart = QWidget(self.groupDashboardWorkspaceDetail)
        self.widgetDashboardStatusChart.setObjectName(u"widgetDashboardStatusChart")
        self.widgetDashboardStatusChart.setMinimumSize(QSize(240, 280))
        self.layoutDashboardStatusChart = QVBoxLayout(self.widgetDashboardStatusChart)
        self.layoutDashboardStatusChart.setObjectName(u"layoutDashboardStatusChart")
        self.spacerDashboardChartTop = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutDashboardStatusChart.addItem(self.spacerDashboardChartTop)

        self.spacerDashboardChartBottom = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutDashboardStatusChart.addItem(self.spacerDashboardChartBottom)


        self.layoutDashboardStatus.addWidget(self.widgetDashboardStatusChart)

        self.tableDashboardStatuses = QTableWidget(self.groupDashboardWorkspaceDetail)
        if (self.tableDashboardStatuses.columnCount() < 3):
            self.tableDashboardStatuses.setColumnCount(3)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableDashboardStatuses.setHorizontalHeaderItem(0, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tableDashboardStatuses.setHorizontalHeaderItem(1, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.tableDashboardStatuses.setHorizontalHeaderItem(2, __qtablewidgetitem7)
        if (self.tableDashboardStatuses.rowCount() < 8):
            self.tableDashboardStatuses.setRowCount(8)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(0, 0, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(0, 1, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(0, 2, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(1, 0, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(1, 1, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(1, 2, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(2, 0, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(2, 1, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(2, 2, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(3, 0, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(3, 1, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(3, 2, __qtablewidgetitem19)
        __qtablewidgetitem20 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(4, 0, __qtablewidgetitem20)
        __qtablewidgetitem21 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(4, 1, __qtablewidgetitem21)
        __qtablewidgetitem22 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(4, 2, __qtablewidgetitem22)
        __qtablewidgetitem23 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(5, 0, __qtablewidgetitem23)
        __qtablewidgetitem24 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(5, 1, __qtablewidgetitem24)
        __qtablewidgetitem25 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(5, 2, __qtablewidgetitem25)
        __qtablewidgetitem26 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(6, 0, __qtablewidgetitem26)
        __qtablewidgetitem27 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(6, 1, __qtablewidgetitem27)
        __qtablewidgetitem28 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(6, 2, __qtablewidgetitem28)
        __qtablewidgetitem29 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(7, 0, __qtablewidgetitem29)
        __qtablewidgetitem30 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(7, 1, __qtablewidgetitem30)
        __qtablewidgetitem31 = QTableWidgetItem()
        self.tableDashboardStatuses.setItem(7, 2, __qtablewidgetitem31)
        self.tableDashboardStatuses.setObjectName(u"tableDashboardStatuses")
        self.tableDashboardStatuses.setMinimumSize(QSize(360, 282))
        self.tableDashboardStatuses.setMaximumSize(QSize(16777215, 282))
        self.tableDashboardStatuses.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tableDashboardStatuses.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tableDashboardStatuses.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableDashboardStatuses.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.tableDashboardStatuses.setShowGrid(False)
        self.tableDashboardStatuses.setRowCount(8)
        self.tableDashboardStatuses.setColumnCount(3)
        self.tableDashboardStatuses.horizontalHeader().setDefaultSectionSize(110)
        self.tableDashboardStatuses.horizontalHeader().setStretchLastSection(True)
        self.tableDashboardStatuses.verticalHeader().setVisible(False)
        self.tableDashboardStatuses.verticalHeader().setDefaultSectionSize(30)

        self.layoutDashboardStatus.addWidget(self.tableDashboardStatuses)

        self.layoutDashboardStatus.setStretch(1, 1)

        self.layoutDashboardWorkspaceDetail.addLayout(self.layoutDashboardStatus)

        self.layoutDashboardAttention = QHBoxLayout()
        self.layoutDashboardAttention.setObjectName(u"layoutDashboardAttention")
        self.labelDashboardSourceChanged = QLabel(self.groupDashboardWorkspaceDetail)
        self.labelDashboardSourceChanged.setObjectName(u"labelDashboardSourceChanged")

        self.layoutDashboardAttention.addWidget(self.labelDashboardSourceChanged)

        self.spacerDashboardAttention = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutDashboardAttention.addItem(self.spacerDashboardAttention)


        self.layoutDashboardWorkspaceDetail.addLayout(self.layoutDashboardAttention)


        self.layoutDashboardContent.addWidget(self.groupDashboardWorkspaceDetail)

        self.spacerDashboardBottom = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutDashboardContent.addItem(self.spacerDashboardBottom)

        self.scrollAreaDashboard.setWidget(self.widgetDashboardContent)

        self.layoutDashboardPage.addWidget(self.scrollAreaDashboard)

        self.stackTranslationView.addWidget(self.pageDashboard)
        self.pageList = QWidget()
        self.pageList.setObjectName(u"pageList")
        self.layoutListPage = QVBoxLayout(self.pageList)
        self.layoutListPage.setObjectName(u"layoutListPage")
        self.layoutListPage.setContentsMargins(0, 0, 0, 0)
        self.tableTranslations = ChatReferenceTable(self.pageList)
        if (self.tableTranslations.columnCount() < 5):
            self.tableTranslations.setColumnCount(5)
        __qtablewidgetitem32 = QTableWidgetItem()
        self.tableTranslations.setHorizontalHeaderItem(0, __qtablewidgetitem32)
        __qtablewidgetitem33 = QTableWidgetItem()
        self.tableTranslations.setHorizontalHeaderItem(1, __qtablewidgetitem33)
        __qtablewidgetitem34 = QTableWidgetItem()
        self.tableTranslations.setHorizontalHeaderItem(2, __qtablewidgetitem34)
        __qtablewidgetitem35 = QTableWidgetItem()
        self.tableTranslations.setHorizontalHeaderItem(3, __qtablewidgetitem35)
        __qtablewidgetitem36 = QTableWidgetItem()
        self.tableTranslations.setHorizontalHeaderItem(4, __qtablewidgetitem36)
        self.tableTranslations.setObjectName(u"tableTranslations")
        self.tableTranslations.setStyleSheet(u"QTableWidget {\n"
"    background-color: palette(window);\n"
"    alternate-background-color: palette(alternate-base);\n"
"    color: palette(text);\n"
"    gridline-color: palette(mid);\n"
"}\n"
"QTableWidget::item {\n"
"    background-color: palette(base);\n"
"    border-right: 1px solid palette(mid);\n"
"}\n"
"QTableWidget::item:selected {\n"
"    background-color: palette(highlight);\n"
"    color: palette(highlighted-text);\n"
"}\n"
"QHeaderView {\n"
"    background-color: palette(window);\n"
"    color: palette(text);\n"
"}\n"
"QHeaderView::section {\n"
"    background-color: palette(button);\n"
"    color: palette(button-text);\n"
"    border: 0;\n"
"    border-right: 1px solid palette(mid);\n"
"    border-bottom: 1px solid palette(mid);\n"
"    padding: 4px 8px;\n"
"}\n"
"QTableCornerButton::section {\n"
"    background-color: palette(window);\n"
"    border: 0;\n"
"    border-right: 1px solid palette(mid);\n"
"    border-bottom: 1px solid palette(mid);\n"
"}")
        self.tableTranslations.setAlternatingRowColors(True)
        self.tableTranslations.setSelectionMode(QAbstractItemView.SelectionMode.ExtendedSelection)
        self.tableTranslations.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableTranslations.setSortingEnabled(True)
        self.tableTranslations.setWordWrap(True)
        self.tableTranslations.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.tableTranslations.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.tableTranslations.verticalHeader().setVisible(False)

        self.layoutListPage.addWidget(self.tableTranslations)

        self.stackTranslationView.addWidget(self.pageList)
        self.pageFocus = QWidget()
        self.pageFocus.setObjectName(u"pageFocus")
        self.layoutFocusPage = QVBoxLayout(self.pageFocus)
        self.layoutFocusPage.setObjectName(u"layoutFocusPage")
        self.layoutFocusPage.setContentsMargins(0, 0, 0, 0)
        self.splitterMain = QSplitter(self.pageFocus)
        self.splitterMain.setObjectName(u"splitterMain")
        self.splitterMain.setOrientation(Qt.Orientation.Horizontal)
        self.frameFiles = QFrame(self.splitterMain)
        self.frameFiles.setObjectName(u"frameFiles")
        self.frameFiles.setMinimumSize(QSize(0, 0))
        self.frameFiles.setMaximumSize(QSize(420, 16777215))
        self.frameFiles.setFrameShape(QFrame.Shape.StyledPanel)
        self.layoutFiles = QVBoxLayout(self.frameFiles)
        self.layoutFiles.setObjectName(u"layoutFiles")
        self.labelFiles = QLabel(self.frameFiles)
        self.labelFiles.setObjectName(u"labelFiles")

        self.layoutFiles.addWidget(self.labelFiles)

        self.listFocusUnits = QListWidget(self.frameFiles)
        self.listFocusUnits.setObjectName(u"listFocusUnits")
        self.listFocusUnits.setAlternatingRowColors(True)
        self.listFocusUnits.setUniformItemSizes(True)

        self.layoutFiles.addWidget(self.listFocusUnits)

        self.layoutFocusPagination = QHBoxLayout()
        self.layoutFocusPagination.setSpacing(2)
        self.layoutFocusPagination.setObjectName(u"layoutFocusPagination")
        self.buttonFocusFirstPage = QToolButton(self.frameFiles)
        self.buttonFocusFirstPage.setObjectName(u"buttonFocusFirstPage")
        self.buttonFocusFirstPage.setMaximumSize(QSize(22, 26))

        self.layoutFocusPagination.addWidget(self.buttonFocusFirstPage)

        self.buttonFocusPrevPage = QToolButton(self.frameFiles)
        self.buttonFocusPrevPage.setObjectName(u"buttonFocusPrevPage")
        self.buttonFocusPrevPage.setMaximumSize(QSize(22, 26))

        self.layoutFocusPagination.addWidget(self.buttonFocusPrevPage)

        self.layoutScrubberInner = QHBoxLayout()
        self.layoutScrubberInner.setObjectName(u"layoutScrubberInner")
        self.layoutScrubberInner.setContentsMargins(0, 0, 0, 0)

        self.layoutFocusPagination.addLayout(self.layoutScrubberInner)

        self.buttonFocusNextPage = QToolButton(self.frameFiles)
        self.buttonFocusNextPage.setObjectName(u"buttonFocusNextPage")
        self.buttonFocusNextPage.setMaximumSize(QSize(22, 26))

        self.layoutFocusPagination.addWidget(self.buttonFocusNextPage)

        self.buttonFocusLastPage = QToolButton(self.frameFiles)
        self.buttonFocusLastPage.setObjectName(u"buttonFocusLastPage")
        self.buttonFocusLastPage.setMaximumSize(QSize(22, 26))

        self.layoutFocusPagination.addWidget(self.buttonFocusLastPage)

        self.spinFocusPageSize = QSpinBox(self.frameFiles)
        self.spinFocusPageSize.setObjectName(u"spinFocusPageSize")
        self.spinFocusPageSize.setMinimumSize(QSize(75, 26))
        self.spinFocusPageSize.setMaximumSize(QSize(85, 26))
        self.spinFocusPageSize.setMinimum(10)
        self.spinFocusPageSize.setMaximum(500)
        self.spinFocusPageSize.setSingleStep(10)
        self.spinFocusPageSize.setValue(50)

        self.layoutFocusPagination.addWidget(self.spinFocusPageSize)


        self.layoutFiles.addLayout(self.layoutFocusPagination)

        self.splitterMain.addWidget(self.frameFiles)
        self.widgetFocusContent = QWidget(self.splitterMain)
        self.widgetFocusContent.setObjectName(u"widgetFocusContent")
        self.layoutFocusContent = QVBoxLayout(self.widgetFocusContent)
        self.layoutFocusContent.setObjectName(u"layoutFocusContent")
        self.layoutFocusContent.setContentsMargins(0, 0, 0, 0)
        self.layoutFocusHeader = QHBoxLayout()
        self.layoutFocusHeader.setObjectName(u"layoutFocusHeader")
        self.buttonPrevious = QPushButton(self.widgetFocusContent)
        self.buttonPrevious.setObjectName(u"buttonPrevious")

        self.layoutFocusHeader.addWidget(self.buttonPrevious)

        self.spacerFocusHeaderLeft = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutFocusHeader.addItem(self.spacerFocusHeaderLeft)

        self.labelPosition = QLabel(self.widgetFocusContent)
        self.labelPosition.setObjectName(u"labelPosition")
        self.labelPosition.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.layoutFocusHeader.addWidget(self.labelPosition)

        self.spacerFocusHeaderRight = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutFocusHeader.addItem(self.spacerFocusHeaderRight)

        self.buttonNext = QPushButton(self.widgetFocusContent)
        self.buttonNext.setObjectName(u"buttonNext")

        self.layoutFocusHeader.addWidget(self.buttonNext)


        self.layoutFocusContent.addLayout(self.layoutFocusHeader)

        self.layoutKeyInfo = QFormLayout()
        self.layoutKeyInfo.setObjectName(u"layoutKeyInfo")
        self.labelKeyTitle = QLabel(self.widgetFocusContent)
        self.labelKeyTitle.setObjectName(u"labelKeyTitle")

        self.layoutKeyInfo.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelKeyTitle)

        self.editKey = QLineEdit(self.widgetFocusContent)
        self.editKey.setObjectName(u"editKey")
        self.editKey.setReadOnly(True)

        self.layoutKeyInfo.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editKey)

        self.labelFileTitle = QLabel(self.widgetFocusContent)
        self.labelFileTitle.setObjectName(u"labelFileTitle")

        self.layoutKeyInfo.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelFileTitle)

        self.editFile = QLineEdit(self.widgetFocusContent)
        self.editFile.setObjectName(u"editFile")
        self.editFile.setReadOnly(True)

        self.layoutKeyInfo.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editFile)


        self.layoutFocusContent.addLayout(self.layoutKeyInfo)

        self.splitterFocusTexts = QSplitter(self.widgetFocusContent)
        self.splitterFocusTexts.setObjectName(u"splitterFocusTexts")
        self.splitterFocusTexts.setOrientation(Qt.Orientation.Vertical)
        self.groupSource = QGroupBox(self.splitterFocusTexts)
        self.groupSource.setObjectName(u"groupSource")
        self.layoutSource = QVBoxLayout(self.groupSource)
        self.layoutSource.setObjectName(u"layoutSource")
        self.editSource = GlossaryTextEdit(self.groupSource)
        self.editSource.setObjectName(u"editSource")
        self.editSource.setReadOnly(True)

        self.layoutSource.addWidget(self.editSource)

        self.splitterFocusTexts.addWidget(self.groupSource)
        self.groupTranslation = QGroupBox(self.splitterFocusTexts)
        self.groupTranslation.setObjectName(u"groupTranslation")
        self.layoutTranslation = QVBoxLayout(self.groupTranslation)
        self.layoutTranslation.setObjectName(u"layoutTranslation")
        self.editTranslation = QPlainTextEdit(self.groupTranslation)
        self.editTranslation.setObjectName(u"editTranslation")

        self.layoutTranslation.addWidget(self.editTranslation)

        self.splitterFocusTexts.addWidget(self.groupTranslation)

        self.layoutFocusContent.addWidget(self.splitterFocusTexts)

        self.layoutFocusActions = QHBoxLayout()
        self.layoutFocusActions.setObjectName(u"layoutFocusActions")
        self.buttonRevert = QPushButton(self.widgetFocusContent)
        self.buttonRevert.setObjectName(u"buttonRevert")

        self.layoutFocusActions.addWidget(self.buttonRevert)

        self.buttonCopySource = QPushButton(self.widgetFocusContent)
        self.buttonCopySource.setObjectName(u"buttonCopySource")

        self.layoutFocusActions.addWidget(self.buttonCopySource)

        self.frameAiTranslateSplit = QFrame(self.widgetFocusContent)
        self.frameAiTranslateSplit.setObjectName(u"frameAiTranslateSplit")
        self.frameAiTranslateSplit.setFrameShape(QFrame.Shape.NoFrame)
        self.layoutAiTranslateSplit = QHBoxLayout(self.frameAiTranslateSplit)
        self.layoutAiTranslateSplit.setSpacing(0)
        self.layoutAiTranslateSplit.setObjectName(u"layoutAiTranslateSplit")
        self.layoutAiTranslateSplit.setContentsMargins(0, 0, 0, 0)
        self.buttonAiTranslate = QPushButton(self.frameAiTranslateSplit)
        self.buttonAiTranslate.setObjectName(u"buttonAiTranslate")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.buttonAiTranslate.sizePolicy().hasHeightForWidth())
        self.buttonAiTranslate.setSizePolicy(sizePolicy1)

        self.layoutAiTranslateSplit.addWidget(self.buttonAiTranslate)

        self.buttonAiTranslateAllModels = QPushButton(self.frameAiTranslateSplit)
        self.buttonAiTranslateAllModels.setObjectName(u"buttonAiTranslateAllModels")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.buttonAiTranslateAllModels.sizePolicy().hasHeightForWidth())
        self.buttonAiTranslateAllModels.setSizePolicy(sizePolicy2)
        self.buttonAiTranslateAllModels.setMinimumSize(QSize(26, 0))
        self.buttonAiTranslateAllModels.setMaximumSize(QSize(26, 16777215))
        self.buttonAiTranslateAllModels.setText(u"\u25be")

        self.layoutAiTranslateSplit.addWidget(self.buttonAiTranslateAllModels)


        self.layoutFocusActions.addWidget(self.frameAiTranslateSplit)

        self.spacerFocusActions = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutFocusActions.addItem(self.spacerFocusActions)

        self.buttonSaveSplit = QToolButton(self.widgetFocusContent)
        self.buttonSaveSplit.setObjectName(u"buttonSaveSplit")
        self.buttonSaveSplit.setPopupMode(QToolButton.ToolButtonPopupMode.MenuButtonPopup)
        self.buttonSaveSplit.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)

        self.layoutFocusActions.addWidget(self.buttonSaveSplit)


        self.layoutFocusContent.addLayout(self.layoutFocusActions)

        self.splitterMain.addWidget(self.widgetFocusContent)

        self.layoutFocusPage.addWidget(self.splitterMain)

        self.stackTranslationView.addWidget(self.pageFocus)

        self.layoutWorkspace.addWidget(self.stackTranslationView)

        self.stackMain.addWidget(self.pageWorkspace)

        self.layoutRoot.addWidget(self.stackMain)

        MainWindow.setCentralWidget(self.centralWidget)
        self.menuBar = QMenuBar(MainWindow)
        self.menuBar.setObjectName(u"menuBar")
        self.menuBar.setGeometry(QRect(0, 0, 1440, 33))
        self.menuFile = QMenu(self.menuBar)
        self.menuFile.setObjectName(u"menuFile")
        self.menuEdit = QMenu(self.menuBar)
        self.menuEdit.setObjectName(u"menuEdit")
        self.menuTranslate = QMenu(self.menuBar)
        self.menuTranslate.setObjectName(u"menuTranslate")
        self.menuView = QMenu(self.menuBar)
        self.menuView.setObjectName(u"menuView")
        self.menuSettings = QMenu(self.menuBar)
        self.menuSettings.setObjectName(u"menuSettings")
        self.menuHelp = QMenu(self.menuBar)
        self.menuHelp.setObjectName(u"menuHelp")
        MainWindow.setMenuBar(self.menuBar)
        self.dockAiSettings = QDockWidget(MainWindow)
        self.dockAiSettings.setObjectName(u"dockAiSettings")
        self.dockAiSettings.setMinimumSize(QSize(240, 348))
        self.dockAiSettingsContents = QWidget()
        self.dockAiSettingsContents.setObjectName(u"dockAiSettingsContents")
        self.layoutDockAiSettings = QVBoxLayout(self.dockAiSettingsContents)
        self.layoutDockAiSettings.setSpacing(10)
        self.layoutDockAiSettings.setObjectName(u"layoutDockAiSettings")
        self.layoutDockAiSettings.setContentsMargins(12, 12, 12, 12)
        self.buttonGuideModels = QPushButton(self.dockAiSettingsContents)
        self.buttonGuideModels.setObjectName(u"buttonGuideModels")
        self.buttonGuideModels.setAutoDefault(False)

        self.layoutDockAiSettings.addWidget(self.buttonGuideModels)

        self.labelTranslationModels = QLabel(self.dockAiSettingsContents)
        self.labelTranslationModels.setObjectName(u"labelTranslationModels")
        self.labelTranslationModels.setWordWrap(True)

        self.layoutDockAiSettings.addWidget(self.labelTranslationModels)

        self.buttonTranslationSettings = QPushButton(self.dockAiSettingsContents)
        self.buttonTranslationSettings.setObjectName(u"buttonTranslationSettings")

        self.layoutDockAiSettings.addWidget(self.buttonTranslationSettings)

        self.checkAutoReview = QCheckBox(self.dockAiSettingsContents)
        self.checkAutoReview.setObjectName(u"checkAutoReview")

        self.layoutDockAiSettings.addWidget(self.checkAutoReview)

        self.labelReviewModel = QLabel(self.dockAiSettingsContents)
        self.labelReviewModel.setObjectName(u"labelReviewModel")

        self.layoutDockAiSettings.addWidget(self.labelReviewModel)

        self.comboReviewModel = QComboBox(self.dockAiSettingsContents)
        self.comboReviewModel.setObjectName(u"comboReviewModel")

        self.layoutDockAiSettings.addWidget(self.comboReviewModel)

        self.labelReviewThinking = QLabel(self.dockAiSettingsContents)
        self.labelReviewThinking.setObjectName(u"labelReviewThinking")

        self.layoutDockAiSettings.addWidget(self.labelReviewThinking)

        self.comboReviewThinking = QComboBox(self.dockAiSettingsContents)
        self.comboReviewThinking.setObjectName(u"comboReviewThinking")

        self.layoutDockAiSettings.addWidget(self.comboReviewThinking)

        self.labelToneChoice = QLabel(self.dockAiSettingsContents)
        self.labelToneChoice.setObjectName(u"labelToneChoice")

        self.layoutDockAiSettings.addWidget(self.labelToneChoice)

        self.comboTone = QComboBox(self.dockAiSettingsContents)
        self.comboTone.setObjectName(u"comboTone")

        self.layoutDockAiSettings.addWidget(self.comboTone)

        self.buttonManageTone = QPushButton(self.dockAiSettingsContents)
        self.buttonManageTone.setObjectName(u"buttonManageTone")

        self.layoutDockAiSettings.addWidget(self.buttonManageTone)

        self.labelGlossaryChoice = QLabel(self.dockAiSettingsContents)
        self.labelGlossaryChoice.setObjectName(u"labelGlossaryChoice")

        self.layoutDockAiSettings.addWidget(self.labelGlossaryChoice)

        self.comboGlossary = QComboBox(self.dockAiSettingsContents)
        self.comboGlossary.setObjectName(u"comboGlossary")

        self.layoutDockAiSettings.addWidget(self.comboGlossary)

        self.labelGlossaryChain = QLabel(self.dockAiSettingsContents)
        self.labelGlossaryChain.setObjectName(u"labelGlossaryChain")
        self.labelGlossaryChain.setWordWrap(True)

        self.layoutDockAiSettings.addWidget(self.labelGlossaryChain)

        self.buttonManageGlossary = QPushButton(self.dockAiSettingsContents)
        self.buttonManageGlossary.setObjectName(u"buttonManageGlossary")

        self.layoutDockAiSettings.addWidget(self.buttonManageGlossary)

        self.spacerDockAi = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutDockAiSettings.addItem(self.spacerDockAi)

        self.dockAiSettings.setWidget(self.dockAiSettingsContents)
        MainWindow.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dockAiSettings)
        self.dockAiChat = QDockWidget(MainWindow)
        self.dockAiChat.setObjectName(u"dockAiChat")
        self.dockAiChat.setMinimumSize(QSize(240, 366))
        self.dockAiChatContents = QWidget()
        self.dockAiChatContents.setObjectName(u"dockAiChatContents")
        self.layoutAiChat = QVBoxLayout(self.dockAiChatContents)
        self.layoutAiChat.setObjectName(u"layoutAiChat")
        self.layoutAiChat.setContentsMargins(12, 12, 12, 12)
        self.layoutChatHeader = QHBoxLayout()
        self.layoutChatHeader.setObjectName(u"layoutChatHeader")
        self.spacerChatHeader = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutChatHeader.addItem(self.spacerChatHeader)

        self.buttonChatNew = QPushButton(self.dockAiChatContents)
        self.buttonChatNew.setObjectName(u"buttonChatNew")

        self.layoutChatHeader.addWidget(self.buttonChatNew)

        self.buttonChatOptions = QPushButton(self.dockAiChatContents)
        self.buttonChatOptions.setObjectName(u"buttonChatOptions")
        self.buttonChatOptions.setText(u"\u22ef")

        self.layoutChatHeader.addWidget(self.buttonChatOptions)


        self.layoutAiChat.addLayout(self.layoutChatHeader)

        self.scrollChatHistory = ChatWebView(self.dockAiChatContents)
        self.scrollChatHistory.setObjectName(u"scrollChatHistory")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Expanding)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(1)
        sizePolicy3.setHeightForWidth(self.scrollChatHistory.sizePolicy().hasHeightForWidth())
        self.scrollChatHistory.setSizePolicy(sizePolicy3)

        self.layoutAiChat.addWidget(self.scrollChatHistory)

        self.labelChatStatus = QLabel(self.dockAiChatContents)
        self.labelChatStatus.setObjectName(u"labelChatStatus")
        self.labelChatStatus.setWordWrap(True)

        self.layoutAiChat.addWidget(self.labelChatStatus)

        self.frameChatInput = QFrame(self.dockAiChatContents)
        self.frameChatInput.setObjectName(u"frameChatInput")
        self.frameChatInput.setStyleSheet(u"QFrame#frameChatInput {\n"
"    background-color: palette(base);\n"
"    border: 1px solid palette(mid);\n"
"    border-radius: 8px;\n"
"    padding: 0px;\n"
"}\n"
"QTextEdit#editChatMessage {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}\n"
"QPushButton#buttonChatModel,\n"
"QPushButton#buttonChatVoice,\n"
"QPushButton#buttonChatSend {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"    border-radius: 4px;\n"
"}\n"
"QPushButton#buttonChatModel:hover:enabled,\n"
"QPushButton#buttonChatVoice:hover:enabled,\n"
"QPushButton#buttonChatSend:hover:enabled {\n"
"    background-color: rgba(128, 128, 128, 40);\n"
"}")
        self.layoutChatInput = QVBoxLayout(self.frameChatInput)
        self.layoutChatInput.setSpacing(0)
        self.layoutChatInput.setObjectName(u"layoutChatInput")
        self.layoutChatInput.setContentsMargins(6, 6, 6, 6)
        self.editChatMessage = ChatComposer(self.frameChatInput)
        self.editChatMessage.setObjectName(u"editChatMessage")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.editChatMessage.sizePolicy().hasHeightForWidth())
        self.editChatMessage.setSizePolicy(sizePolicy4)
        self.editChatMessage.setMinimumSize(QSize(0, 60))
        self.editChatMessage.setMaximumSize(QSize(16777215, 100))

        self.layoutChatInput.addWidget(self.editChatMessage)

        self.layoutChatSend = QHBoxLayout()
        self.layoutChatSend.setSpacing(0)
        self.layoutChatSend.setObjectName(u"layoutChatSend")
        self.buttonChatAttach = QPushButton(self.frameChatInput)
        self.buttonChatAttach.setObjectName(u"buttonChatAttach")
        self.buttonChatAttach.setText(u"\uff0b")

        self.layoutChatSend.addWidget(self.buttonChatAttach)

        self.buttonChatModel = ComboMenuButton(self.frameChatInput)
        self.buttonChatModel.setObjectName(u"buttonChatModel")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
        sizePolicy5.setHorizontalStretch(1)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.buttonChatModel.sizePolicy().hasHeightForWidth())
        self.buttonChatModel.setSizePolicy(sizePolicy5)
        self.buttonChatModel.setMinimumSize(QSize(90, 0))
        self.buttonChatModel.setStyleSheet(u"QPushButton#buttonChatModel {\n"
"    text-align: left;\n"
"    padding: 0px;\n"
"}\n"
"QPushButton#buttonChatModel::menu-indicator {\n"
"    subcontrol-origin: border;\n"
"    subcontrol-position: right center;\n"
"    right: 8px;\n"
"}")

        self.layoutChatSend.addWidget(self.buttonChatModel)

        self.buttonChatVoice = QPushButton(self.frameChatInput)
        self.buttonChatVoice.setObjectName(u"buttonChatVoice")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.buttonChatVoice.sizePolicy().hasHeightForWidth())
        self.buttonChatVoice.setSizePolicy(sizePolicy6)
        self.buttonChatVoice.setVisible(True)

        self.layoutChatSend.addWidget(self.buttonChatVoice)

        self.buttonChatSend = QPushButton(self.frameChatInput)
        self.buttonChatSend.setObjectName(u"buttonChatSend")
        sizePolicy6.setHeightForWidth(self.buttonChatSend.sizePolicy().hasHeightForWidth())
        self.buttonChatSend.setSizePolicy(sizePolicy6)

        self.layoutChatSend.addWidget(self.buttonChatSend)


        self.layoutChatInput.addLayout(self.layoutChatSend)


        self.layoutAiChat.addWidget(self.frameChatInput)

        self.layoutAiChat.setStretch(1, 1)
        self.dockAiChat.setWidget(self.dockAiChatContents)
        MainWindow.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dockAiChat)
        self.dockGlossary = QDockWidget(MainWindow)
        self.dockGlossary.setObjectName(u"dockGlossary")
        self.dockGlossary.setMinimumSize(QSize(240, 300))
        self.dockGlossaryContents = QWidget()
        self.dockGlossaryContents.setObjectName(u"dockGlossaryContents")
        self.layoutDockGlossary = QVBoxLayout(self.dockGlossaryContents)
        self.layoutDockGlossary.setSpacing(8)
        self.layoutDockGlossary.setObjectName(u"layoutDockGlossary")
        self.layoutDockGlossary.setContentsMargins(12, 12, 12, 12)
        self.labelGlossaryDockName = QLabel(self.dockGlossaryContents)
        self.labelGlossaryDockName.setObjectName(u"labelGlossaryDockName")
        self.labelGlossaryDockName.setWordWrap(True)

        self.layoutDockGlossary.addWidget(self.labelGlossaryDockName)

        self.layoutGlossaryDockActions = QHBoxLayout()
        self.layoutGlossaryDockActions.setObjectName(u"layoutGlossaryDockActions")
        self.buttonGlossaryDockAdd = QPushButton(self.dockGlossaryContents)
        self.buttonGlossaryDockAdd.setObjectName(u"buttonGlossaryDockAdd")

        self.layoutGlossaryDockActions.addWidget(self.buttonGlossaryDockAdd)

        self.spacerGlossaryDockHeader = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutGlossaryDockActions.addItem(self.spacerGlossaryDockHeader)

        self.buttonGlossaryDockManage = QPushButton(self.dockGlossaryContents)
        self.buttonGlossaryDockManage.setObjectName(u"buttonGlossaryDockManage")

        self.layoutGlossaryDockActions.addWidget(self.buttonGlossaryDockManage)


        self.layoutDockGlossary.addLayout(self.layoutGlossaryDockActions)

        self.layoutGlossaryFilter = QVBoxLayout()
        self.layoutGlossaryFilter.setSpacing(6)
        self.layoutGlossaryFilter.setObjectName(u"layoutGlossaryFilter")
        self.layoutGlossaryFilterMode = QHBoxLayout()
        self.layoutGlossaryFilterMode.setObjectName(u"layoutGlossaryFilterMode")
        self.buttonGlossaryFilterMatched = QPushButton(self.dockGlossaryContents)
        self.buttonGlossaryFilterMatched.setObjectName(u"buttonGlossaryFilterMatched")
        self.buttonGlossaryFilterMatched.setCheckable(True)
        self.buttonGlossaryFilterMatched.setChecked(True)
        self.buttonGlossaryFilterMatched.setAutoExclusive(True)

        self.layoutGlossaryFilterMode.addWidget(self.buttonGlossaryFilterMatched)

        self.buttonGlossaryFilterAll = QPushButton(self.dockGlossaryContents)
        self.buttonGlossaryFilterAll.setObjectName(u"buttonGlossaryFilterAll")
        self.buttonGlossaryFilterAll.setCheckable(True)
        self.buttonGlossaryFilterAll.setAutoExclusive(True)

        self.layoutGlossaryFilterMode.addWidget(self.buttonGlossaryFilterAll)


        self.layoutGlossaryFilter.addLayout(self.layoutGlossaryFilterMode)

        self.editGlossarySearch = QLineEdit(self.dockGlossaryContents)
        self.editGlossarySearch.setObjectName(u"editGlossarySearch")
        self.editGlossarySearch.setClearButtonEnabled(True)

        self.layoutGlossaryFilter.addWidget(self.editGlossarySearch)


        self.layoutDockGlossary.addLayout(self.layoutGlossaryFilter)

        self.tableGlossaryDock = QTableWidget(self.dockGlossaryContents)
        if (self.tableGlossaryDock.columnCount() < 3):
            self.tableGlossaryDock.setColumnCount(3)
        __qtablewidgetitem37 = QTableWidgetItem()
        self.tableGlossaryDock.setHorizontalHeaderItem(0, __qtablewidgetitem37)
        __qtablewidgetitem38 = QTableWidgetItem()
        self.tableGlossaryDock.setHorizontalHeaderItem(1, __qtablewidgetitem38)
        __qtablewidgetitem39 = QTableWidgetItem()
        self.tableGlossaryDock.setHorizontalHeaderItem(2, __qtablewidgetitem39)
        self.tableGlossaryDock.setObjectName(u"tableGlossaryDock")
        self.tableGlossaryDock.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tableGlossaryDock.setAlternatingRowColors(True)
        self.tableGlossaryDock.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tableGlossaryDock.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tableGlossaryDock.verticalHeader().setVisible(False)

        self.layoutDockGlossary.addWidget(self.tableGlossaryDock)

        self.frameGlossaryDetail = QFrame(self.dockGlossaryContents)
        self.frameGlossaryDetail.setObjectName(u"frameGlossaryDetail")
        self.frameGlossaryDetail.setFrameShape(QFrame.Shape.StyledPanel)
        self.layoutGlossaryDetail = QVBoxLayout(self.frameGlossaryDetail)
        self.layoutGlossaryDetail.setSpacing(4)
        self.layoutGlossaryDetail.setObjectName(u"layoutGlossaryDetail")
        self.layoutGlossaryDetail.setContentsMargins(8, 8, 8, 8)
        self.labelGlossaryDetailHeader = QLabel(self.frameGlossaryDetail)
        self.labelGlossaryDetailHeader.setObjectName(u"labelGlossaryDetailHeader")
        self.labelGlossaryDetailHeader.setWordWrap(True)

        self.layoutGlossaryDetail.addWidget(self.labelGlossaryDetailHeader)

        self.labelGlossaryDetailMeta = QLabel(self.frameGlossaryDetail)
        self.labelGlossaryDetailMeta.setObjectName(u"labelGlossaryDetailMeta")
        self.labelGlossaryDetailMeta.setWordWrap(True)

        self.layoutGlossaryDetail.addWidget(self.labelGlossaryDetailMeta)

        self.layoutGlossaryDetailButtons = QHBoxLayout()
        self.layoutGlossaryDetailButtons.setObjectName(u"layoutGlossaryDetailButtons")
        self.buttonGlossaryInsert = QPushButton(self.frameGlossaryDetail)
        self.buttonGlossaryInsert.setObjectName(u"buttonGlossaryInsert")

        self.layoutGlossaryDetailButtons.addWidget(self.buttonGlossaryInsert)

        self.spacerGlossaryDetail = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutGlossaryDetailButtons.addItem(self.spacerGlossaryDetail)

        self.buttonGlossaryEdit = QPushButton(self.frameGlossaryDetail)
        self.buttonGlossaryEdit.setObjectName(u"buttonGlossaryEdit")

        self.layoutGlossaryDetailButtons.addWidget(self.buttonGlossaryEdit)


        self.layoutGlossaryDetail.addLayout(self.layoutGlossaryDetailButtons)


        self.layoutDockGlossary.addWidget(self.frameGlossaryDetail)

        self.layoutDockGlossary.setStretch(3, 1)
        self.dockGlossary.setWidget(self.dockGlossaryContents)
        MainWindow.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dockGlossary)
        self.statusBar = QStatusBar(MainWindow)
        self.statusBar.setObjectName(u"statusBar")
        self.progressTranslation = QProgressBar(self.statusBar)
        self.progressTranslation.setObjectName(u"progressTranslation")
        self.progressTranslation.setGeometry(QRect(0, 0, 180, 30))
        self.progressTranslation.setMinimumSize(QSize(180, 0))
        self.progressTranslation.setValue(0)
        self.progressTranslation.setTextVisible(True)
        MainWindow.setStatusBar(self.statusBar)

        self.menuBar.addAction(self.menuFile.menuAction())
        self.menuBar.addAction(self.menuEdit.menuAction())
        self.menuBar.addAction(self.menuTranslate.menuAction())
        self.menuBar.addAction(self.menuView.menuAction())
        self.menuBar.addAction(self.menuSettings.menuAction())
        self.menuBar.addAction(self.menuHelp.menuAction())
        self.menuFile.addAction(self.actionNewProject)
        self.menuFile.addSeparator()
        self.menuFile.addAction(self.actionExit)
        self.menuEdit.addAction(self.actionUndo)
        self.menuEdit.addAction(self.actionRedo)
        self.menuEdit.addSeparator()
        self.menuEdit.addAction(self.actionFind)
        self.menuTranslate.addAction(self.actionTranslateAll)
        self.menuTranslate.addAction(self.actionPauseTranslation)
        self.menuTranslate.addAction(self.actionStopTranslation)
        self.menuTranslate.addSeparator()
        self.menuTranslate.addAction(self.actionTranslateSelected)
        self.menuTranslate.addAction(self.actionTranslateUntranslated)
        self.menuTranslate.addSeparator()
        self.menuTranslate.addAction(self.actionBatchJobs)
        self.menuView.addAction(self.actionDashboardMode)
        self.menuView.addAction(self.actionListMode)
        self.menuView.addAction(self.actionFocusMode)
        self.menuView.addSeparator()
        self.menuView.addAction(self.actionToggleAiPanel)
        self.menuView.addAction(self.actionToggleAiChat)
        self.menuView.addAction(self.actionToggleGlossaryDock)
        self.menuSettings.addAction(self.actionSettings)
        self.menuHelp.addAction(self.actionUserGuide)
        self.menuHelp.addAction(self.actionContextGuide)
        self.menuHelp.addSeparator()
        self.menuHelp.addAction(self.actionInitialSetup)
        self.menuHelp.addAction(self.actionProblems)
        self.menuHelp.addSeparator()
        self.menuHelp.addAction(self.actionAbout)

        self.retranslateUi(MainWindow)

        self.stackMain.setCurrentIndex(0)
        self.tabProjectInputs.setCurrentIndex(0)
        self.stackWorkspaceControls.setCurrentIndex(1)
        self.stackTranslationView.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Autolingua Desktop", None))
        self.actionNewProject.setText(QCoreApplication.translate("MainWindow", u"\u65b0\u898f\u30d7\u30ed\u30b8\u30a7\u30af\u30c8...", None))
#if QT_CONFIG(shortcut)
        self.actionNewProject.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+N", None))
#endif // QT_CONFIG(shortcut)
        self.actionExit.setText(QCoreApplication.translate("MainWindow", u"\u7d42\u4e86", None))
        self.actionUndo.setText(QCoreApplication.translate("MainWindow", u"\u5143\u306b\u623b\u3059", None))
        self.actionRedo.setText(QCoreApplication.translate("MainWindow", u"\u3084\u308a\u76f4\u3059", None))
        self.actionFind.setText(QCoreApplication.translate("MainWindow", u"\u691c\u7d22", None))
        self.actionTranslateAll.setText(QCoreApplication.translate("MainWindow", u"\u5168\u7ffb\u8a33", None))
        self.actionPauseTranslation.setText(QCoreApplication.translate("MainWindow", u"\u4e00\u6642\u505c\u6b62", None))
        self.actionStopTranslation.setText(QCoreApplication.translate("MainWindow", u"\u505c\u6b62", None))
        self.actionTranslateSelected.setText(QCoreApplication.translate("MainWindow", u"\u9078\u629e\u884c\u3092\u7ffb\u8a33", None))
        self.actionTranslateUntranslated.setText(QCoreApplication.translate("MainWindow", u"\u672a\u7ffb\u8a33\u306e\u307f\u7ffb\u8a33", None))
        self.actionBatchJobs.setText(QCoreApplication.translate("MainWindow", u"\u30d0\u30c3\u30c1\u30b8\u30e7\u30d6\u306e\u7ba1\u7406\u2026", None))
        self.actionDashboardMode.setText(QCoreApplication.translate("MainWindow", u"\u6982\u8981\u30e2\u30fc\u30c9", None))
        self.actionListMode.setText(QCoreApplication.translate("MainWindow", u"\u4e00\u89a7\u30e2\u30fc\u30c9", None))
        self.actionFocusMode.setText(QCoreApplication.translate("MainWindow", u"\u96c6\u4e2d\u30e2\u30fc\u30c9", None))
        self.actionSettings.setText(QCoreApplication.translate("MainWindow", u"\u8a2d\u5b9a", None))
        self.actionProblems.setText(QCoreApplication.translate("MainWindow", u"\u554f\u984c\u4e00\u89a7", None))
        self.actionAbout.setText(QCoreApplication.translate("MainWindow", u"\u30d0\u30fc\u30b8\u30e7\u30f3\u60c5\u5831", None))
        self.actionInitialSetup.setText(QCoreApplication.translate("MainWindow", u"\u521d\u671f\u30bb\u30c3\u30c8\u30a2\u30c3\u30d7\u30a6\u30a3\u30b6\u30fc\u30c9\u2026", None))
        self.actionToggleAiChat.setText(QCoreApplication.translate("MainWindow", u"AI\u30c1\u30e3\u30c3\u30c8", None))
        self.actionToggleAiPanel.setText(QCoreApplication.translate("MainWindow", u"AI\u8a2d\u5b9a\u30d1\u30cd\u30eb", None))
        self.actionToggleGlossaryDock.setText(QCoreApplication.translate("MainWindow", u"\u7528\u8a9e\u96c6\u30d1\u30cd\u30eb", None))
        self.actionUserGuide.setText(QCoreApplication.translate("MainWindow", u"\u30e6\u30fc\u30b6\u30fc\u30ac\u30a4\u30c9", None))
#if QT_CONFIG(tooltip)
        self.actionUserGuide.setToolTip(QCoreApplication.translate("MainWindow", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.actionContextGuide.setText(QCoreApplication.translate("MainWindow", u"\u3053\u306e\u753b\u9762\u306e\u30ac\u30a4\u30c9", None))
#if QT_CONFIG(tooltip)
        self.actionContextGuide.setToolTip(QCoreApplication.translate("MainWindow", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.actionChatGuide.setText(QCoreApplication.translate("MainWindow", u"\u4f7f\u3044\u65b9\u3092\u958b\u304f", None))
#if QT_CONFIG(tooltip)
        self.actionChatGuide.setToolTip(QCoreApplication.translate("MainWindow", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.labelTitleProject.setText(QCoreApplication.translate("MainWindow", u"\u30d7\u30ed\u30b8\u30a7\u30af\u30c8\u4f5c\u6210", None))
        self.buttonGuideCreate.setText(QCoreApplication.translate("MainWindow", u"\u4f5c\u6210\u624b\u9806", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideCreate.setToolTip(QCoreApplication.translate("MainWindow", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.labelIconPreview.setText(QCoreApplication.translate("MainWindow", u"\u30a2\u30a4\u30b3\u30f3\u753b\u50cf\n"
"\u672a\u8a2d\u5b9a", None))
        self.buttonProcessIcon.setText(QCoreApplication.translate("MainWindow", u"\u52a0\u5de5", None))
#if QT_CONFIG(tooltip)
        self.buttonProcessIcon.setToolTip(QCoreApplication.translate("MainWindow", u"\u30b5\u30e0\u30cd\u30a4\u30eb\u753b\u50cf\u3092\u52a0\u5de5", None))
#endif // QT_CONFIG(tooltip)
        self.editIconPath.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u672a\u9078\u629e", None))
        self.labelProjectName.setText(QCoreApplication.translate("MainWindow", u"\u30d7\u30ed\u30b8\u30a7\u30af\u30c8\u540d:", None))
        self.editProjectName.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u30d7\u30ed\u30b8\u30a7\u30af\u30c8\u540d\u3092\u5165\u529b\uff08\u7701\u7565\u6642\u306f\u81ea\u52d5\u8a2d\u5b9a\uff09", None))
        self.labelGame.setText(QCoreApplication.translate("MainWindow", u"\u30b2\u30fc\u30e0:", None))
        self.labelOutputPath.setText(QCoreApplication.translate("MainWindow", u"\u51fa\u529b\u5148\u30d5\u30a9\u30eb\u30c0 (\u4efb\u610f):", None))
        self.editOutputPath.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u672a\u6307\u5b9a\u6642\u306f\u7ffb\u8a33\u5143\u3068\u540c\u3058\u5834\u6240\u306b\u51fa\u529b", None))
#if QT_CONFIG(tooltip)
        self.buttonBrowseOutput.setToolTip(QCoreApplication.translate("MainWindow", u"\u7ffb\u8a33\u30d5\u30a1\u30a4\u30eb\u306e\u51fa\u529b\u5148\u30d5\u30a9\u30eb\u30c0\u3092\u9078\u629e", None))
#endif // QT_CONFIG(tooltip)
        self.buttonBrowseOutput.setText(QCoreApplication.translate("MainWindow", u"\u53c2\u7167...", None))
        self.labelSourceSlot.setText(QCoreApplication.translate("MainWindow", u"\u30d5\u30a1\u30a4\u30eb\u306e\u7d5e\u308a\u8fbc\u307f:", None))
        self.labelSourceLanguage.setText(QCoreApplication.translate("MainWindow", u"\u539f\u6587\u306e\u8a00\u8a9e:", None))
        self.labelTargetPrompt.setText(QCoreApplication.translate("MainWindow", u"\u8ffd\u52a0\u3055\u308c\u305f\u539f\u6587:", None))
        self.tabProjectInputs.setTabText(self.tabProjectInputs.indexOf(self.tabSource), QCoreApplication.translate("MainWindow", u"\u539f\u6587", None))
#if QT_CONFIG(tooltip)
        self.tabProjectInputs.setTabToolTip(self.tabProjectInputs.indexOf(self.tabSource), QCoreApplication.translate("MainWindow", u"\u7ffb\u8a33\u5bfe\u8c61\u306e\u30d5\u30a1\u30a4\u30eb\u307e\u305f\u306f\u30d5\u30a9\u30eb\u30c0\u3092\u8ffd\u52a0\u3057\u307e\u3059\uff08\u5fc5\u9808\uff09", None))
#endif // QT_CONFIG(tooltip)
        self.labelInheritSlot.setText(QCoreApplication.translate("MainWindow", u"\u30d5\u30a1\u30a4\u30eb\u306e\u7d5e\u308a\u8fbc\u307f:", None))
        self.labelInheritLanguage.setText(QCoreApplication.translate("MainWindow", u"\u8a33\u6587\u306e\u8a00\u8a9e:", None))
        self.labelEmbeddedTranslations.setText(QCoreApplication.translate("MainWindow", u"\u539f\u6587\u306eParaTranz JSON\u306b\u542b\u307e\u308c\u308b\u8a33\u6587\u3082\u3001\u3053\u306e\u8a00\u8a9e\u3078\u7d99\u627f\u3057\u307e\u3059\u3002", None))
        self.labelInheritDropPrompt.setText(QCoreApplication.translate("MainWindow", u"\u65e2\u5b58\u306e\u7ffb\u8a33\u6e08\u307f\u30d5\u30a1\u30a4\u30eb\u30fb\u30d5\u30a9\u30eb\u30c0\u3092\u3053\u3053\u306b\u30c9\u30ed\u30c3\u30d7", None))
        self.labelInheritPrompt.setText(QCoreApplication.translate("MainWindow", u"\u8ffd\u52a0\u3055\u308c\u305f\u65e2\u5b58\u8a33:", None))
        self.labelInheritState.setText(QCoreApplication.translate("MainWindow", u"\u53d6\u308a\u8fbc\u307f\u6642\u306e\u72b6\u614b:", None))
        self.tabProjectInputs.setTabText(self.tabProjectInputs.indexOf(self.tabInherit), QCoreApplication.translate("MainWindow", u"\u7ffb\u8a33\u3092\u7d99\u627f", None))
#if QT_CONFIG(tooltip)
        self.tabProjectInputs.setTabToolTip(self.tabProjectInputs.indexOf(self.tabInherit), QCoreApplication.translate("MainWindow", u"\u65e2\u5b58\u306e\u7ffb\u8a33\u30d5\u30a1\u30a4\u30eb\u304b\u3089\u8a33\u6587\u3092\u5f15\u304d\u7d99\u304e\u307e\u3059\uff08\u539f\u6587\u8ffd\u52a0\u5f8c\u306b\u6709\u52b9\u5316\uff09", None))
#endif // QT_CONFIG(tooltip)
        self.labelCreateProjectHint.setText("")
        self.buttonCreateProject.setText(QCoreApplication.translate("MainWindow", u"\u30d7\u30ed\u30b8\u30a7\u30af\u30c8\u4f5c\u6210", None))
        self.labelTitleRecent.setText(QCoreApplication.translate("MainWindow", u"\u904e\u53bb\u306e\u30d7\u30ed\u30b8\u30a7\u30af\u30c8", None))
        self.labelSubtitleRecent.setText(QCoreApplication.translate("MainWindow", u"\u6700\u8fd1\u958b\u3044\u305f\u30d7\u30ed\u30b8\u30a7\u30af\u30c8\u5c65\u6b74", None))
        self.buttonDashboardMode.setText(QCoreApplication.translate("MainWindow", u"\u6982\u8981", None))
        self.buttonListMode.setText(QCoreApplication.translate("MainWindow", u"\u4e00\u89a7", None))
        self.buttonFocusMode.setText(QCoreApplication.translate("MainWindow", u"\u96c6\u4e2d", None))
        self.checkProjectNotification.setText(QCoreApplication.translate("MainWindow", u"\u66f4\u65b0\u901a\u77e5", None))
        self.buttonGuideWorkspace.setText(QCoreApplication.translate("MainWindow", u"\u30ac\u30a4\u30c9", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideWorkspace.setToolTip(QCoreApplication.translate("MainWindow", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.buttonProjectNotificationSettings.setToolTip(QCoreApplication.translate("MainWindow", u"\u3053\u306e\u30d7\u30ed\u30b8\u30a7\u30af\u30c8\u306e\u901a\u77e5\u8a2d\u5b9a", None))
#endif // QT_CONFIG(tooltip)
        self.buttonProjectSourceUpdate.setText(QCoreApplication.translate("MainWindow", u"\u66f4\u65b0\u5185\u5bb9\u3092\u78ba\u8a8d", None))
        self.labelSourceLangTitle.setText(QCoreApplication.translate("MainWindow", u"\u539f\u6587:", None))
        self.labelSourceLanguageWork.setText(QCoreApplication.translate("MainWindow", u"\u82f1\u8a9e (en-US)", None))
        self.labelLangArrow.setText(QCoreApplication.translate("MainWindow", u"\u2192", None))
        self.labelTargetLanguage.setText(QCoreApplication.translate("MainWindow", u"\u7ffb\u8a33\u5148:", None))
        self.buttonAddLanguage.setText(QCoreApplication.translate("MainWindow", u"\uff0b \u8a00\u8a9e\u3092\u8ffd\u52a0", None))
        self.labelTargetSlot.setText(QCoreApplication.translate("MainWindow", u"\u51fa\u529b\u30b9\u30ed\u30c3\u30c8:", None))
        self.buttonTranslateAll.setText(QCoreApplication.translate("MainWindow", u"\u5168\u7ffb\u8a33", None))
        self.searchBar.setProperty(u"placeholderText", QCoreApplication.translate("MainWindow", u"\u691c\u7d22\uff08\u4f8b\uff1afile:\u4f1a\u8a71.json AND source:\u9b54\u6cd5\uff09", None))
        self.searchBar.setProperty(u"queryToolTip", QCoreApplication.translate("MainWindow", u"key: \u30ad\u30fc / source: \u539f\u6587 / target: \u8a33\u6587 / context: \u30b3\u30f3\u30c6\u30ad\u30b9\u30c8 / file: \u30d5\u30a1\u30a4\u30eb\u540d\n"
"status: \u8868\u793a\u30b9\u30c6\u30fc\u30bf\u30b9 / regex:/\u30d1\u30bf\u30fc\u30f3/\u30d5\u30e9\u30b0: \u6b63\u898f\u8868\u73fe\n"
"\u6307\u5b9a\u306a\u3057\u306f\u5168\u4f53\u691c\u7d22\u3002AND\u30fbOR\u30fbNOT\u30fb\u5148\u982d\u306e -\u30fb\u62ec\u5f27\u306b\u5bfe\u5fdc\u3002\u7a7a\u767d\u533a\u5207\u308a\u306fAND\u3067\u3059\u3002\n"
"\u512a\u5148\u9806\u4f4d\uff1a\u62ec\u5f27 \u2192 NOT\u30fb- \u2192 AND \u2192 OR\u3002\u6f14\u7b97\u5b50\u306f\u5927\u6587\u5b57\u5c0f\u6587\u5b57\u3092\u533a\u5225\u3057\u307e\u305b\u3093\u3002\n"
"\u7a7a\u767d\u3092\u542b\u3080\u8a9e\u306f\u5f15\u7528\u7b26\u3067\u56f2\u307f\u307e\u3059\u3002\u30d0\u30c3\u30af\u30b9\u30e9\u30c3\u30b7\u30e5\u3067\u7279\u6b8a\u6587\u5b57\u3092\u30a8\u30b9\u30b1\u30fc\u30d7\u3067\u304d\u307e\u3059\u3002\n"
"\u6b63\u898f\u8868\u73fe\u30dc\u30bf\u30f3ON\u3067\u306f\u5165\u529b\u5168\u4f53\u3092"
                        "\u6b63\u898f\u8868\u73fe\u3068\u3057\u3066\u6271\u3044\u307e\u3059\u3002\n"
"\u72b6\u614b\u30d5\u30a3\u30eb\u30bf\u30fc\u306e\u7bc4\u56f2\u5185\u3067\u691c\u7d22\u3057\u307e\u3059\u3002\u7f6e\u63db\u306f\u5358\u4e00\u6761\u4ef6\u3067\u6307\u5b9a\u306a\u3057\u3001\u307e\u305f\u306f target: \u306e\u5834\u5408\u306b\u5229\u7528\u3067\u304d\u307e\u3059\u3002", None))
#if QT_CONFIG(tooltip)
        self.buttonDisplaySettings.setToolTip(QCoreApplication.translate("MainWindow", u"\u6587\u7ae0\u306e\u8868\u793a\u8a2d\u5b9a", None))
#endif // QT_CONFIG(tooltip)
        self.editReplace.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u7f6e\u63db\u5f8c\u306e\u6587\u5b57\u5217", None))
#if QT_CONFIG(tooltip)
        self.editReplace.setToolTip(QCoreApplication.translate("MainWindow", u"\u6b63\u898f\u8868\u73fe\u3067\u306f\u53c2\u7167\uff08\\1\u3001\\g<name>\uff09\u3092\u4f7f\u7528\u3067\u304d\u307e\u3059", None))
#endif // QT_CONFIG(tooltip)
        self.buttonReplace.setText(QCoreApplication.translate("MainWindow", u"\u7f6e\u63db", None))
#if QT_CONFIG(tooltip)
        self.buttonReplace.setToolTip(QCoreApplication.translate("MainWindow", u"\u9078\u629e\u4e2d\u306e\u9805\u76ee\u306e\u8a33\u6587\u3067\u3001\u6700\u521d\u306e\u4e00\u81f4\u7b87\u6240\u3092\u7f6e\u63db", None))
#endif // QT_CONFIG(tooltip)
        self.buttonReplaceAll.setText(QCoreApplication.translate("MainWindow", u"\u3059\u3079\u3066\u7f6e\u63db", None))
#if QT_CONFIG(tooltip)
        self.buttonReplaceAll.setToolTip(QCoreApplication.translate("MainWindow", u"\u73fe\u5728\u306e\u7d5e\u308a\u8fbc\u307f\u7d50\u679c\u306e\u8a33\u6587\u3092\u3059\u3079\u3066\u7f6e\u63db", None))
#endif // QT_CONFIG(tooltip)
        self.labelReplaceTarget.setText(QCoreApplication.translate("MainWindow", u"\u7f6e\u63db\u5bfe\u8c61\uff1a\u8a33\u6587\uff08\u30ed\u30c3\u30af\u4e2d\u30fb\u975e\u8868\u793a\u30fb\u7ffb\u8a33\u51e6\u7406\u4e2d\u3092\u9664\u304f\uff09", None))
        self.labelSearchResult.setText(QCoreApplication.translate("MainWindow", u"\u4e00\u81f4\uff1a0\u4ef6", None))
        self.groupDashboardProject.setTitle(QCoreApplication.translate("MainWindow", u"\u30d7\u30ed\u30b8\u30a7\u30af\u30c8\u6982\u8981", None))
        self.labelDashboardProjectName.setText(QCoreApplication.translate("MainWindow", u"\u30d7\u30ed\u30b8\u30a7\u30af\u30c8\u540d\uff1a\u2014", None))
        self.labelDashboardSourceLanguage.setText(QCoreApplication.translate("MainWindow", u"\u539f\u6587\uff1a\u2014", None))
        self.labelDashboardFileCount.setText(QCoreApplication.translate("MainWindow", u"\u30d5\u30a1\u30a4\u30eb\uff1a\u2014", None))
        self.labelDashboardSourceUnitCount.setText(QCoreApplication.translate("MainWindow", u"\u539f\u6587\u4ef6\u6570\uff1a\u2014", None))
        self.groupDashboardWorkspaces.setTitle(QCoreApplication.translate("MainWindow", u"\u30ef\u30fc\u30af\u30b9\u30da\u30fc\u30b9", None))
        self.labelDashboardWorkspaceHint.setText(QCoreApplication.translate("MainWindow", u"\u8a00\u8a9e\u3092\u9078\u629e\u3059\u308b\u3068\u3001\u30b9\u30c6\u30fc\u30bf\u30b9\u5185\u8a33\u3092\u8868\u793a\u3057\u307e\u3059\u3002", None))
        self.buttonDashboardAddLanguage.setText(QCoreApplication.translate("MainWindow", u"\uff0b \u8a00\u8a9e\u3092\u8ffd\u52a0", None))
        ___qtablewidgetitem = self.tableDashboardWorkspaces.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"\u8a00\u8a9e", None))
        ___qtablewidgetitem1 = self.tableDashboardWorkspaces.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"\u7ffb\u8a33\u9032\u6357", None))
        ___qtablewidgetitem2 = self.tableDashboardWorkspaces.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"\u672a\u7ffb\u8a33", None))
        ___qtablewidgetitem3 = self.tableDashboardWorkspaces.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"\u78ba\u8a8d\u6e08\u307f", None))
        ___qtablewidgetitem4 = self.tableDashboardWorkspaces.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"\u8981\u78ba\u8a8d", None))
#if QT_CONFIG(accessibility)
        self.tableDashboardWorkspaces.setAccessibleName(QCoreApplication.translate("MainWindow", u"\u30ef\u30fc\u30af\u30b9\u30da\u30fc\u30b9\u3054\u3068\u306e\u7ffb\u8a33\u72b6\u6cc1", None))
#endif // QT_CONFIG(accessibility)
        self.groupDashboardWorkspaceDetail.setTitle(QCoreApplication.translate("MainWindow", u"\u30ef\u30fc\u30af\u30b9\u30da\u30fc\u30b9\u8a73\u7d30", None))
        self.labelDashboardSelectedWorkspace.setText(QCoreApplication.translate("MainWindow", u"\u30ef\u30fc\u30af\u30b9\u30da\u30fc\u30b9\u3092\u9078\u629e\u3057\u3066\u304f\u3060\u3055\u3044", None))
        self.labelDashboardStatusTitle.setText(QCoreApplication.translate("MainWindow", u"\u30b9\u30c6\u30fc\u30bf\u30b9\u5185\u8a33", None))
#if QT_CONFIG(accessibility)
        self.widgetDashboardStatusChart.setAccessibleName(QCoreApplication.translate("MainWindow", u"\u30b9\u30c6\u30fc\u30bf\u30b9\u5185\u8a33\u306e\u30c9\u30fc\u30ca\u30c4\u30b0\u30e9\u30d5", None))
#endif // QT_CONFIG(accessibility)
        ___qtablewidgetitem5 = self.tableDashboardStatuses.horizontalHeaderItem(0)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"\u30b9\u30c6\u30fc\u30bf\u30b9", None))
        ___qtablewidgetitem6 = self.tableDashboardStatuses.horizontalHeaderItem(1)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"\u4ef6\u6570", None))
        ___qtablewidgetitem7 = self.tableDashboardStatuses.horizontalHeaderItem(2)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"\u5272\u5408", None))

        __sortingEnabled = self.tableDashboardStatuses.isSortingEnabled()
        self.tableDashboardStatuses.setSortingEnabled(False)
        ___qtablewidgetitem8 = self.tableDashboardStatuses.item(0, 0)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"\u672a\u7ffb\u8a33", None))
        ___qtablewidgetitem9 = self.tableDashboardStatuses.item(0, 1)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem10 = self.tableDashboardStatuses.item(0, 2)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem11 = self.tableDashboardStatuses.item(1, 0)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"AI\u7ffb\u8a33\u6e08\u307f", None))
        ___qtablewidgetitem12 = self.tableDashboardStatuses.item(1, 1)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem13 = self.tableDashboardStatuses.item(1, 2)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem14 = self.tableDashboardStatuses.item(2, 0)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("MainWindow", u"\u624b\u52d5\u7ffb\u8a33\u6e08\u307f", None))
        ___qtablewidgetitem15 = self.tableDashboardStatuses.item(2, 1)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem16 = self.tableDashboardStatuses.item(2, 2)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem17 = self.tableDashboardStatuses.item(3, 0)
        ___qtablewidgetitem17.setText(QCoreApplication.translate("MainWindow", u"AI\u78ba\u8a8d\u6e08\u307f", None))
        ___qtablewidgetitem18 = self.tableDashboardStatuses.item(3, 1)
        ___qtablewidgetitem18.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem19 = self.tableDashboardStatuses.item(3, 2)
        ___qtablewidgetitem19.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem20 = self.tableDashboardStatuses.item(4, 0)
        ___qtablewidgetitem20.setText(QCoreApplication.translate("MainWindow", u"\u4eba\u306e\u78ba\u8a8d\u6e08\u307f", None))
        ___qtablewidgetitem21 = self.tableDashboardStatuses.item(4, 1)
        ___qtablewidgetitem21.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem22 = self.tableDashboardStatuses.item(4, 2)
        ___qtablewidgetitem22.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem23 = self.tableDashboardStatuses.item(5, 0)
        ___qtablewidgetitem23.setText(QCoreApplication.translate("MainWindow", u"\u8981\u78ba\u8a8d", None))
        ___qtablewidgetitem24 = self.tableDashboardStatuses.item(5, 1)
        ___qtablewidgetitem24.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem25 = self.tableDashboardStatuses.item(5, 2)
        ___qtablewidgetitem25.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem26 = self.tableDashboardStatuses.item(6, 0)
        ___qtablewidgetitem26.setText(QCoreApplication.translate("MainWindow", u"\u30ed\u30c3\u30af", None))
        ___qtablewidgetitem27 = self.tableDashboardStatuses.item(6, 1)
        ___qtablewidgetitem27.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem28 = self.tableDashboardStatuses.item(6, 2)
        ___qtablewidgetitem28.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem29 = self.tableDashboardStatuses.item(7, 0)
        ___qtablewidgetitem29.setText(QCoreApplication.translate("MainWindow", u"\u975e\u8868\u793a", None))
        ___qtablewidgetitem30 = self.tableDashboardStatuses.item(7, 1)
        ___qtablewidgetitem30.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        ___qtablewidgetitem31 = self.tableDashboardStatuses.item(7, 2)
        ___qtablewidgetitem31.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        self.tableDashboardStatuses.setSortingEnabled(__sortingEnabled)

#if QT_CONFIG(accessibility)
        self.tableDashboardStatuses.setAccessibleName(QCoreApplication.translate("MainWindow", u"\u30b9\u30c6\u30fc\u30bf\u30b9\u3054\u3068\u306e\u4ef6\u6570\u3068\u5272\u5408", None))
#endif // QT_CONFIG(accessibility)
        self.labelDashboardSourceChanged.setText(QCoreApplication.translate("MainWindow", u"\u539f\u6587\u66f4\u65b0\uff1a\u2014\u4ef6", None))
        ___qtablewidgetitem32 = self.tableTranslations.horizontalHeaderItem(0)
        ___qtablewidgetitem32.setText(QCoreApplication.translate("MainWindow", u"\u30ad\u30fc", None))
        ___qtablewidgetitem33 = self.tableTranslations.horizontalHeaderItem(1)
        ___qtablewidgetitem33.setText(QCoreApplication.translate("MainWindow", u"\u539f\u6587", None))
        ___qtablewidgetitem34 = self.tableTranslations.horizontalHeaderItem(2)
        ___qtablewidgetitem34.setText(QCoreApplication.translate("MainWindow", u"\u8a33\u6587", None))
        ___qtablewidgetitem35 = self.tableTranslations.horizontalHeaderItem(3)
        ___qtablewidgetitem35.setText(QCoreApplication.translate("MainWindow", u"\u72b6\u614b", None))
        ___qtablewidgetitem36 = self.tableTranslations.horizontalHeaderItem(4)
        ___qtablewidgetitem36.setText(QCoreApplication.translate("MainWindow", u"\u30d5\u30a1\u30a4\u30eb", None))
        self.labelFiles.setText(QCoreApplication.translate("MainWindow", u"\u6587\u4e00\u89a7", None))
#if QT_CONFIG(tooltip)
        self.buttonFocusFirstPage.setToolTip(QCoreApplication.translate("MainWindow", u"\u6700\u521d\u306e\u30da\u30fc\u30b8", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.buttonFocusPrevPage.setToolTip(QCoreApplication.translate("MainWindow", u"\u524d\u306e\u30da\u30fc\u30b8", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.buttonFocusNextPage.setToolTip(QCoreApplication.translate("MainWindow", u"\u6b21\u306e\u30da\u30fc\u30b8", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.buttonFocusLastPage.setToolTip(QCoreApplication.translate("MainWindow", u"\u6700\u5f8c\u306e\u30da\u30fc\u30b8", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.spinFocusPageSize.setToolTip(QCoreApplication.translate("MainWindow", u"1\u30da\u30fc\u30b8\u306e\u8868\u793a\u4ef6\u6570", None))
#endif // QT_CONFIG(tooltip)
        self.buttonPrevious.setText(QCoreApplication.translate("MainWindow", u"\u2190 \u524d\u3078", None))
        self.labelPosition.setText(QCoreApplication.translate("MainWindow", u"0 / 0", None))
        self.buttonNext.setText(QCoreApplication.translate("MainWindow", u"\u6b21\u3078 \u2192", None))
        self.labelKeyTitle.setText(QCoreApplication.translate("MainWindow", u"\u30ad\u30fc", None))
        self.labelFileTitle.setText(QCoreApplication.translate("MainWindow", u"\u30d5\u30a1\u30a4\u30eb", None))
        self.groupSource.setTitle(QCoreApplication.translate("MainWindow", u"\u539f\u6587", None))
        self.groupTranslation.setTitle(QCoreApplication.translate("MainWindow", u"\u8a33\u6587", None))
        self.buttonRevert.setText(QCoreApplication.translate("MainWindow", u"\u5143\u306b\u623b\u3059", None))
        self.buttonCopySource.setText(QCoreApplication.translate("MainWindow", u"\u539f\u6587\u3092\u30b3\u30d4\u30fc", None))
        self.buttonAiTranslate.setText(QCoreApplication.translate("MainWindow", u"AI\u7ffb\u8a33", None))
#if QT_CONFIG(tooltip)
        self.buttonAiTranslateAllModels.setToolTip(QCoreApplication.translate("MainWindow", u"\u5168\u30e2\u30c7\u30eb\u7ffb\u8a33", None))
#endif // QT_CONFIG(tooltip)
        self.buttonSaveSplit.setText(QCoreApplication.translate("MainWindow", u"\u4fdd\u5b58", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"\u30d5\u30a1\u30a4\u30eb", None))
        self.menuEdit.setTitle(QCoreApplication.translate("MainWindow", u"\u7de8\u96c6", None))
        self.menuTranslate.setTitle(QCoreApplication.translate("MainWindow", u"\u7ffb\u8a33", None))
        self.menuView.setTitle(QCoreApplication.translate("MainWindow", u"\u8868\u793a", None))
        self.menuSettings.setTitle(QCoreApplication.translate("MainWindow", u"\u8a2d\u5b9a", None))
        self.menuHelp.setTitle(QCoreApplication.translate("MainWindow", u"\u30d8\u30eb\u30d7", None))
        self.dockAiSettings.setWindowTitle(QCoreApplication.translate("MainWindow", u"AI\u8a2d\u5b9a", None))
        self.buttonGuideModels.setText(QCoreApplication.translate("MainWindow", u"AI\u8a2d\u5b9a\u306e\u30ac\u30a4\u30c9", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideModels.setToolTip(QCoreApplication.translate("MainWindow", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.labelTranslationModels.setText(QCoreApplication.translate("MainWindow", u"\u9ad8\u30e2\u30c7\u30eb\uff1a\u672a\u8a2d\u5b9a\n"
"\u4f4e\u30e2\u30c7\u30eb\uff1a\u672a\u8a2d\u5b9a", None))
        self.buttonTranslationSettings.setText(QCoreApplication.translate("MainWindow", u"\u7ffb\u8a33\u8a2d\u5b9a\u3092\u958b\u304f\u2026", None))
        self.checkAutoReview.setText(QCoreApplication.translate("MainWindow", u"\u7ffb\u8a33\u5f8c\u306bAI\u3067\u6821\u95b2\u3059\u308b", None))
        self.labelReviewModel.setText(QCoreApplication.translate("MainWindow", u"\u6821\u95b2\u30e2\u30c7\u30eb\uff1a", None))
        self.labelReviewThinking.setText(QCoreApplication.translate("MainWindow", u"\u601d\u8003\uff1a", None))
        self.labelToneChoice.setText(QCoreApplication.translate("MainWindow", u"\u53e3\u8abf\uff1a", None))
        self.buttonManageTone.setText(QCoreApplication.translate("MainWindow", u"\u53e3\u8abf\u3092\u7ba1\u7406\u2026", None))
        self.labelGlossaryChoice.setText(QCoreApplication.translate("MainWindow", u"\u4f7f\u7528\u3059\u308b\u7528\u8a9e\u96c6\uff1a", None))
        self.labelGlossaryChain.setText(QCoreApplication.translate("MainWindow", u"\u306a\u3057", None))
        self.buttonManageGlossary.setText(QCoreApplication.translate("MainWindow", u"\u7528\u8a9e\u96c6\u3092\u7ba1\u7406\u2026", None))
        self.dockAiChat.setWindowTitle(QCoreApplication.translate("MainWindow", u"AI\u30c1\u30e3\u30c3\u30c8", None))
        self.buttonChatNew.setText(QCoreApplication.translate("MainWindow", u"\u65b0\u3057\u3044\u4f1a\u8a71", None))
#if QT_CONFIG(tooltip)
        self.buttonChatOptions.setToolTip(QCoreApplication.translate("MainWindow", u"\u64cd\u4f5c\u5bfe\u8c61\u30fb\u5b9f\u884c\u65b9\u6cd5", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.buttonChatOptions.setAccessibleName(QCoreApplication.translate("MainWindow", u"\u64cd\u4f5c\u5bfe\u8c61\u30fb\u5b9f\u884c\u65b9\u6cd5", None))
#endif // QT_CONFIG(accessibility)
        self.labelChatStatus.setText(QCoreApplication.translate("MainWindow", u"\u64cd\u4f5c\u5bfe\u8c61\uff1a\u73fe\u5728\u306e\u30d5\u30a1\u30a4\u30eb\uff08\u691c\u7d22\u30fb\u9078\u629e\u306e\u307f\uff09", None))
        self.editChatMessage.setPlaceholderText(QCoreApplication.translate("MainWindow", u"AI\u3078\u306e\u30e1\u30c3\u30bb\u30fc\u30b8\u3092\u5165\u529b\u2026\uff08Enter\u3067\u9001\u4fe1\u3001Shift\uff0bEnter\u3067\u6539\u884c\uff09", None))
#if QT_CONFIG(tooltip)
        self.buttonChatAttach.setToolTip(QCoreApplication.translate("MainWindow", u"\u753b\u50cf\u30fb\u30d5\u30a1\u30a4\u30eb\u3092\u6dfb\u4ed8", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.buttonChatAttach.setAccessibleName(QCoreApplication.translate("MainWindow", u"\u753b\u50cf\u30fb\u30d5\u30a1\u30a4\u30eb\u3092\u6dfb\u4ed8", None))
#endif // QT_CONFIG(accessibility)
        self.buttonChatModel.setText(QCoreApplication.translate("MainWindow", u"\u30e2\u30c7\u30eb\u3092\u9078\u629e", None))
#if QT_CONFIG(tooltip)
        self.buttonChatVoice.setToolTip(QCoreApplication.translate("MainWindow", u"\u97f3\u58f0\u5165\u529b\u3092\u958b\u304f", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.buttonChatVoice.setAccessibleName(QCoreApplication.translate("MainWindow", u"\u97f3\u58f0\u5165\u529b\u3092\u958b\u304f", None))
#endif // QT_CONFIG(accessibility)
        self.buttonChatVoice.setText("")
#if QT_CONFIG(tooltip)
        self.buttonChatSend.setToolTip(QCoreApplication.translate("MainWindow", u"\u9001\u4fe1", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.buttonChatSend.setAccessibleName(QCoreApplication.translate("MainWindow", u"\u9001\u4fe1", None))
#endif // QT_CONFIG(accessibility)
        self.buttonChatSend.setText("")
        self.dockGlossary.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u7528\u8a9e\u96c6", None))
        self.labelGlossaryDockName.setText(QCoreApplication.translate("MainWindow", u"\u7528\u8a9e\u96c6\uff1a\u306a\u3057", None))
        self.buttonGlossaryDockAdd.setText(QCoreApplication.translate("MainWindow", u"\uff0b \u8ffd\u52a0", None))
        self.buttonGlossaryDockManage.setText(QCoreApplication.translate("MainWindow", u"\u7ba1\u7406\u2026", None))
        self.buttonGlossaryFilterMatched.setText(QCoreApplication.translate("MainWindow", u"\u539f\u6587\u306b\u4e00\u81f4 (0)", None))
        self.buttonGlossaryFilterAll.setText(QCoreApplication.translate("MainWindow", u"\u3059\u3079\u3066 (0)", None))
        self.editGlossarySearch.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u7528\u8a9e\u3092\u7d5e\u308a\u8fbc\u307f\u2026", None))
        ___qtablewidgetitem37 = self.tableGlossaryDock.horizontalHeaderItem(0)
        ___qtablewidgetitem37.setText(QCoreApplication.translate("MainWindow", u"\u539f\u6587", None))
        ___qtablewidgetitem38 = self.tableGlossaryDock.horizontalHeaderItem(1)
        ___qtablewidgetitem38.setText(QCoreApplication.translate("MainWindow", u"\u8a33\u8a9e", None))
        ___qtablewidgetitem39 = self.tableGlossaryDock.horizontalHeaderItem(2)
        ___qtablewidgetitem39.setText(QCoreApplication.translate("MainWindow", u"\u54c1\u8a5e", None))
        self.labelGlossaryDetailHeader.setText(QCoreApplication.translate("MainWindow", u"\u7528\u8a9e\u3092\u9078\u629e\u3059\u308b\u3068\u8a73\u7d30\u3092\u8868\u793a\u3057\u307e\u3059", None))
        self.labelGlossaryDetailMeta.setText("")
        self.buttonGlossaryInsert.setText(QCoreApplication.translate("MainWindow", u"\u8a33\u8a9e\u3092\u633f\u5165", None))
        self.buttonGlossaryEdit.setText(QCoreApplication.translate("MainWindow", u"\u7de8\u96c6", None))
    # retranslateUi


from PySide6.QtWidgets import QMainWindow as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_MainWindow
