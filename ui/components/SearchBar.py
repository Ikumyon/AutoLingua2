# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SearchBar.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLineEdit,
    QSizePolicy, QToolButton, QWidget)

class Ui_SearchBarForm(object):
    def setupUi(self, searchBarContents):
        if not searchBarContents.objectName():
            searchBarContents.setObjectName(u"searchBarContents")
        self.layoutSearchBar = QHBoxLayout(searchBarContents)
        self.layoutSearchBar.setSpacing(6)
        self.layoutSearchBar.setObjectName(u"layoutSearchBar")
        self.layoutSearchBar.setContentsMargins(0, 0, 0, 0)
        self.buttonToggleReplace = QToolButton(searchBarContents)
        self.buttonToggleReplace.setObjectName(u"buttonToggleReplace")
        self.buttonToggleReplace.setCheckable(True)

        self.layoutSearchBar.addWidget(self.buttonToggleReplace)

        self.frameSearch = QFrame(searchBarContents)
        self.frameSearch.setObjectName(u"frameSearch")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frameSearch.sizePolicy().hasHeightForWidth())
        self.frameSearch.setSizePolicy(sizePolicy)
        self.frameSearch.setFrameShape(QFrame.NoFrame)
        self.frameSearch.setFrameShadow(QFrame.Plain)
        self.frameSearch.setStyleSheet(u"QToolButton:!hover:!checked:!pressed { background-color: transparent; }")
        self.layoutSearchField = QHBoxLayout(self.frameSearch)
        self.layoutSearchField.setSpacing(0)
        self.layoutSearchField.setObjectName(u"layoutSearchField")
        self.layoutSearchField.setContentsMargins(0, 0, 0, 0)
        self.editSearch = QLineEdit(self.frameSearch)
        self.editSearch.setObjectName(u"editSearch")
        self.editSearch.setFrame(False)
        self.editSearch.setClearButtonEnabled(True)

        self.layoutSearchField.addWidget(self.editSearch)

        self.buttonSearchCase = QToolButton(self.frameSearch)
        self.buttonSearchCase.setObjectName(u"buttonSearchCase")
        self.buttonSearchCase.setCheckable(True)

        self.layoutSearchField.addWidget(self.buttonSearchCase)

        self.buttonSearchWord = QToolButton(self.frameSearch)
        self.buttonSearchWord.setObjectName(u"buttonSearchWord")
        self.buttonSearchWord.setCheckable(True)

        self.layoutSearchField.addWidget(self.buttonSearchWord)

        self.buttonSearchRegex = QToolButton(self.frameSearch)
        self.buttonSearchRegex.setObjectName(u"buttonSearchRegex")
        self.buttonSearchRegex.setCheckable(True)

        self.layoutSearchField.addWidget(self.buttonSearchRegex)


        self.layoutSearchBar.addWidget(self.frameSearch)


        self.retranslateUi(searchBarContents)

        QMetaObject.connectSlotsByName(searchBarContents)
    # setupUi

    def retranslateUi(self, searchBarContents):
#if QT_CONFIG(tooltip)
        self.buttonToggleReplace.setToolTip(QCoreApplication.translate("SearchBarForm", u"\u7f6e\u63db\u6b04\u3092\u958b\u304f\uff0f\u9589\u3058\u308b", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.buttonToggleReplace.setAccessibleName(QCoreApplication.translate("SearchBarForm", u"\u7f6e\u63db\u6b04\u3092\u958b\u304f\uff0f\u9589\u3058\u308b", None))
#endif // QT_CONFIG(accessibility)
        self.editSearch.setPlaceholderText(QCoreApplication.translate("SearchBarForm", u"\u691c\u7d22", None))
        self.buttonSearchCase.setText(QCoreApplication.translate("SearchBarForm", u"Aa", None))
#if QT_CONFIG(tooltip)
        self.buttonSearchCase.setToolTip(QCoreApplication.translate("SearchBarForm", u"\u5927\u6587\u5b57\u3068\u5c0f\u6587\u5b57\u3092\u533a\u5225\u3059\u308b", None))
#endif // QT_CONFIG(tooltip)
        self.buttonSearchWord.setText(QCoreApplication.translate("SearchBarForm", u"ab", None))
#if QT_CONFIG(tooltip)
        self.buttonSearchWord.setToolTip(QCoreApplication.translate("SearchBarForm", u"\u5358\u8a9e\u5168\u4f53\u306b\u4e00\u81f4\u3059\u308b", None))
#endif // QT_CONFIG(tooltip)
        self.buttonSearchRegex.setText(QCoreApplication.translate("SearchBarForm", u".*", None))
#if QT_CONFIG(tooltip)
        self.buttonSearchRegex.setToolTip(QCoreApplication.translate("SearchBarForm", u"\u6b63\u898f\u8868\u73fe\u3092\u4f7f\u7528\u3059\u308b", None))
#endif // QT_CONFIG(tooltip)
        pass
    # retranslateUi


from PySide6.QtWidgets import QWidget as UI_ROOT_CLASS
UI_FORM_CLASS = Ui_SearchBarForm
