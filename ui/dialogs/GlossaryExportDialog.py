# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GlossaryExportDialog.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialog,
    QDialogButtonBox, QHBoxLayout, QHeaderView, QLabel,
    QPushButton, QSizePolicy, QSplitter, QTreeWidget,
    QTreeWidgetItem, QVBoxLayout, QWidget)

class Ui_GlossaryExportDialog(object):
    def setupUi(self, GlossaryExportDialog):
        if not GlossaryExportDialog.objectName():
            GlossaryExportDialog.setObjectName(u"GlossaryExportDialog")
        GlossaryExportDialog.setSizeGripEnabled(True)
        GlossaryExportDialog.resize(820, 560)
        self.layoutExport = QVBoxLayout(GlossaryExportDialog)
        self.layoutExport.setObjectName(u"layoutExport")
        self.buttonGuideGlossaryExport = QPushButton(GlossaryExportDialog)
        self.buttonGuideGlossaryExport.setObjectName(u"buttonGuideGlossaryExport")
        self.buttonGuideGlossaryExport.setAutoDefault(False)

        self.layoutExport.addWidget(self.buttonGuideGlossaryExport)

        self.labelScope = QLabel(GlossaryExportDialog)
        self.labelScope.setObjectName(u"labelScope")
        self.labelScope.setTextFormat(Qt.TextFormat.PlainText)
        self.labelScope.setWordWrap(True)

        self.layoutExport.addWidget(self.labelScope)

        self.layoutFormat = QHBoxLayout()
        self.layoutFormat.setObjectName(u"layoutFormat")
        self.labelFormat = QLabel(GlossaryExportDialog)
        self.labelFormat.setObjectName(u"labelFormat")

        self.layoutFormat.addWidget(self.labelFormat)

        self.comboExportFormat = QComboBox(GlossaryExportDialog)
        self.comboExportFormat.setObjectName(u"comboExportFormat")

        self.layoutFormat.addWidget(self.comboExportFormat)


        self.layoutExport.addLayout(self.layoutFormat)

        self.layoutDirection = QHBoxLayout()
        self.layoutDirection.setObjectName(u"layoutDirection")
        self.labelExportDirection = QLabel(GlossaryExportDialog)
        self.labelExportDirection.setObjectName(u"labelExportDirection")

        self.layoutDirection.addWidget(self.labelExportDirection)

        self.buttonSwapExport = QPushButton(GlossaryExportDialog)
        self.buttonSwapExport.setObjectName(u"buttonSwapExport")

        self.layoutDirection.addWidget(self.buttonSwapExport)


        self.layoutExport.addLayout(self.layoutDirection)

        self.layoutMode = QHBoxLayout()
        self.layoutMode.setObjectName(u"layoutMode")
        self.labelMode = QLabel(GlossaryExportDialog)
        self.labelMode.setObjectName(u"labelMode")

        self.layoutMode.addWidget(self.labelMode)

        self.comboExportMode = QComboBox(GlossaryExportDialog)
        self.comboExportMode.setObjectName(u"comboExportMode")

        self.layoutMode.addWidget(self.comboExportMode)


        self.layoutExport.addLayout(self.layoutMode)

        self.splitterPreview = QSplitter(GlossaryExportDialog)
        self.splitterPreview.setObjectName(u"splitterPreview")
        self.splitterPreview.setOrientation(Qt.Orientation.Horizontal)
        self.splitterPreview.setChildrenCollapsible(False)
        self.treeCurrent = QTreeWidget(self.splitterPreview)
        self.treeCurrent.setObjectName(u"treeCurrent")
        self.splitterPreview.addWidget(self.treeCurrent)
        self.treeOutput = QTreeWidget(self.splitterPreview)
        self.treeOutput.setObjectName(u"treeOutput")
        self.splitterPreview.addWidget(self.treeOutput)

        self.layoutExport.addWidget(self.splitterPreview)

        self.labelSummary = QLabel(GlossaryExportDialog)
        self.labelSummary.setObjectName(u"labelSummary")
        self.labelSummary.setWordWrap(True)

        self.layoutExport.addWidget(self.labelSummary)

        self.buttonBox = QDialogButtonBox(GlossaryExportDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Save)

        self.layoutExport.addWidget(self.buttonBox)


        self.retranslateUi(GlossaryExportDialog)

        QMetaObject.connectSlotsByName(GlossaryExportDialog)
    # setupUi

    def retranslateUi(self, GlossaryExportDialog):
        GlossaryExportDialog.setWindowTitle(QCoreApplication.translate("GlossaryExportDialog", u"\u7528\u8a9e\u96c6\u3092\u66f8\u304d\u51fa\u3059", None))
        self.buttonGuideGlossaryExport.setText(QCoreApplication.translate("GlossaryExportDialog", u"\u66f8\u304d\u51fa\u3057\u306e\u30ac\u30a4\u30c9", None))
#if QT_CONFIG(tooltip)
        self.buttonGuideGlossaryExport.setToolTip(QCoreApplication.translate("GlossaryExportDialog", u"\u30aa\u30f3\u30e9\u30a4\u30f3\u30ac\u30a4\u30c9\u3092\u30d6\u30e9\u30a6\u30b6\u3067\u958b\u304d\u307e\u3059\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.labelScope.setText(QCoreApplication.translate("GlossaryExportDialog", u"\u5bfe\u8c61\uff1a", None))
        self.labelFormat.setText(QCoreApplication.translate("GlossaryExportDialog", u"\u5f62\u5f0f\uff1a", None))
        self.labelExportDirection.setText("")
        self.buttonSwapExport.setText(QCoreApplication.translate("GlossaryExportDialog", u"\u21c4 \u5165\u308c\u66ff\u3048", None))
        self.labelMode.setText(QCoreApplication.translate("GlossaryExportDialog", u"\u51fa\u3057\u65b9\uff1a", None))
        ___qtreewidgetitem = self.treeCurrent.headerItem()
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("GlossaryExportDialog", u"\u73fe\u5728\u306e\u69cb\u9020", None))
        ___qtreewidgetitem1 = self.treeOutput.headerItem()
        ___qtreewidgetitem1.setText(0, QCoreApplication.translate("GlossaryExportDialog", u"\u66f8\u304d\u51fa\u3059\u5185\u5bb9\uff08\u5168\u8a00\u8a9e\uff09", None))
        self.labelSummary.setText("")
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_GlossaryExportDialog
