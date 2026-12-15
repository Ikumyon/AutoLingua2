# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'BatchJobsDialog.ui'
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
    QHeaderView, QLabel, QPushButton, QSizePolicy,
    QSpacerItem, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_BatchJobsDialog(object):
    def setupUi(self, BatchJobsDialog):
        if not BatchJobsDialog.objectName():
            BatchJobsDialog.setObjectName(u"BatchJobsDialog")
        BatchJobsDialog.resize(780, 460)
        self.verticalLayout = QVBoxLayout(BatchJobsDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.labelDescription = QLabel(BatchJobsDialog)
        self.labelDescription.setObjectName(u"labelDescription")
        self.labelDescription.setWordWrap(True)

        self.verticalLayout.addWidget(self.labelDescription)

        self.tableJobs = QTableWidget(BatchJobsDialog)
        if (self.tableJobs.columnCount() < 6):
            self.tableJobs.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableJobs.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableJobs.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableJobs.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableJobs.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableJobs.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableJobs.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tableJobs.setObjectName(u"tableJobs")
        self.tableJobs.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tableJobs.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tableJobs.setSelectionMode(QAbstractItemView.SingleSelection)

        self.verticalLayout.addWidget(self.tableJobs)

        self.layoutActions = QHBoxLayout()
        self.layoutActions.setObjectName(u"layoutActions")
        self.buttonRefresh = QPushButton(BatchJobsDialog)
        self.buttonRefresh.setObjectName(u"buttonRefresh")

        self.layoutActions.addWidget(self.buttonRefresh)

        self.buttonApply = QPushButton(BatchJobsDialog)
        self.buttonApply.setObjectName(u"buttonApply")

        self.layoutActions.addWidget(self.buttonApply)

        self.buttonCancelJob = QPushButton(BatchJobsDialog)
        self.buttonCancelJob.setObjectName(u"buttonCancelJob")

        self.layoutActions.addWidget(self.buttonCancelJob)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutActions.addItem(self.horizontalSpacer)

        self.buttonClearFinished = QPushButton(BatchJobsDialog)
        self.buttonClearFinished.setObjectName(u"buttonClearFinished")

        self.layoutActions.addWidget(self.buttonClearFinished)

        self.buttonClose = QPushButton(BatchJobsDialog)
        self.buttonClose.setObjectName(u"buttonClose")

        self.layoutActions.addWidget(self.buttonClose)


        self.verticalLayout.addLayout(self.layoutActions)


        self.retranslateUi(BatchJobsDialog)

        QMetaObject.connectSlotsByName(BatchJobsDialog)
    # setupUi

    def retranslateUi(self, BatchJobsDialog):
        BatchJobsDialog.setWindowTitle(QCoreApplication.translate("BatchJobsDialog", u"\u30d0\u30c3\u30c1\u7ffb\u8a33\u30b8\u30e7\u30d6\u306e\u7ba1\u7406", None))
        self.labelDescription.setText(QCoreApplication.translate("BatchJobsDialog", u"\u9001\u4fe1\u6e08\u307f\u306e Batch API \u30b8\u30e7\u30d6\u306e\u72b6\u614b\u78ba\u8a8d\u3068\u7d50\u679c\u53cd\u6620\u3092\u884c\u3044\u307e\u3059\u3002", None))
        ___qtablewidgetitem = self.tableJobs.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("BatchJobsDialog", u"\u4f5c\u6210\u65e5\u6642", None))
        ___qtablewidgetitem1 = self.tableJobs.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("BatchJobsDialog", u"\u30e2\u30c7\u30eb", None))
        ___qtablewidgetitem2 = self.tableJobs.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("BatchJobsDialog", u"\u6bb5\u968e", None))
        ___qtablewidgetitem3 = self.tableJobs.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("BatchJobsDialog", u"\u72b6\u614b", None))
        ___qtablewidgetitem4 = self.tableJobs.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("BatchJobsDialog", u"\u4ef6\u6570", None))
        ___qtablewidgetitem5 = self.tableJobs.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("BatchJobsDialog", u"\u8a73\u7d30", None))
        self.buttonRefresh.setText(QCoreApplication.translate("BatchJobsDialog", u"\u72b6\u614b\u3092\u66f4\u65b0", None))
        self.buttonApply.setText(QCoreApplication.translate("BatchJobsDialog", u"\u7d50\u679c\u3092\u53cd\u6620", None))
        self.buttonCancelJob.setText(QCoreApplication.translate("BatchJobsDialog", u"\u30b8\u30e7\u30d6\u3092\u30ad\u30e3\u30f3\u30bb\u30eb", None))
        self.buttonClearFinished.setText(QCoreApplication.translate("BatchJobsDialog", u"\u5b8c\u4e86\u6e08\u307f\u3092\u524a\u9664", None))
        self.buttonClose.setText(QCoreApplication.translate("BatchJobsDialog", u"\u9589\u3058\u308b", None))
    # retranslateUi


from PySide6.QtWidgets import QDialog as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_BatchJobsDialog
