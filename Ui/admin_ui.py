# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'adminwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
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
from PySide6.QtWidgets import (QAbstractSpinBox, QApplication, QButtonGroup, QCheckBox,
    QDateEdit, QDoubleSpinBox, QFrame, QGroupBox,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QPushButton, QSizePolicy, QStackedWidget,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)
import resources_rc

class Ui_admin_window(object):
    def setupUi(self, admin_window):
        if not admin_window.objectName():
            admin_window.setObjectName(u"admin_window")
        admin_window.resize(1600, 900)
        admin_window.setMinimumSize(QSize(1600, 900))
        admin_window.setMaximumSize(QSize(1600, 900))
        admin_window.setStyleSheet(u"\n"
"background-color: rgb(240, 245, 246);\n"
"color:black;")
        self.centralwidget = QWidget(admin_window)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"QWidget#centralWidget {\n"
"    background-color: rgb(241, 243, 245);\n"
"}")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setGeometry(QRect(220, 80, 1381, 821))
        self.stackedWidget.setStyleSheet(u"\n"
"background-color: rgb(255, 255, 255);\n"
"")
        self.stackedWidget.setFrameShape(QFrame.Shape.NoFrame)
        self.stackedWidget.setFrameShadow(QFrame.Shadow.Raised)
        self.dataimportpage = QWidget()
        self.dataimportpage.setObjectName(u"dataimportpage")
        self.layoutWidget = QWidget(self.dataimportpage)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(20, 60, 568, 66))
        self.labellayout = QVBoxLayout(self.layoutWidget)
        self.labellayout.setSpacing(2)
        self.labellayout.setObjectName(u"labellayout")
        self.labellayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.layoutWidget)
        self.label.setObjectName(u"label")
        self.label.setAutoFillBackground(False)
        self.label.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.labellayout.addWidget(self.label)

        self.label_2 = QLabel(self.layoutWidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setAutoFillBackground(False)
        self.label_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.labellayout.addWidget(self.label_2)

        self.label_3 = QLabel(self.layoutWidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setAutoFillBackground(False)
        self.label_3.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.labellayout.addWidget(self.label_3)

        self.layoutWidget1 = QWidget(self.dataimportpage)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(20, 130, 1341, 681))
        self.tablelayout = QVBoxLayout(self.layoutWidget1)
        self.tablelayout.setObjectName(u"tablelayout")
        self.tablelayout.setContentsMargins(0, 0, 0, 0)
        self.historylabel = QLabel(self.layoutWidget1)
        self.historylabel.setObjectName(u"historylabel")
        self.historylabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.tablelayout.addWidget(self.historylabel)

        self.historytable = QTableWidget(self.layoutWidget1)
        self.historytable.setObjectName(u"historytable")
        self.historytable.setStyleSheet(u"QTableWidget {\n"
"    border: 1px solid rgb(220, 225, 227);\n"
"    border-radius: 6px;\n"
"    background-color: rgb(255, 255, 255);\n"
"    gridline-color: rgb(230, 235, 237);\n"
"    selection-background-color: rgb(230, 245, 245); \n"
"    selection-color: rgb(33, 37, 41); \n"
"    alternate-background-color: rgb(248, 250, 251); \n"
"}\n"
"\n"
"\n"
"QTableWidget::item:focus {\n"
"    border: none;\n"
"    outline: none;\n"
"}\n"
"\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: rgb(230, 245, 245);\n"
"    color: rgb(33, 37, 41);\n"
"    border: none;\n"
"}\n"
"\n"
"\n"
"QTableWidget::item {\n"
"    border: none;\n"
"    padding: 8px;\n"
"    color: rgb(33, 37, 41);\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"\n"
"QHeaderView::section {\n"
"    background-color: rgb(240, 245, 246);\n"
"    color: rgb(33, 37, 41);\n"
"    padding: 10px;\n"
"    border: none;\n"
"    border-bottom: 2px solid rgb(13, 110, 108);\n"
"    font-weight: bold;\n"
"    font-size: 13px;\n"
"}")

        self.tablelayout.addWidget(self.historytable)

        self.layoutWidget2 = QWidget(self.dataimportpage)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(20, 10, 281, 41))
        self.horizontalLayout = QHBoxLayout(self.layoutWidget2)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.loadfilebtn = QPushButton(self.layoutWidget2)
        self.loadfilebtn.setObjectName(u"loadfilebtn")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.loadfilebtn.sizePolicy().hasHeightForWidth())
        self.loadfilebtn.setSizePolicy(sizePolicy)
        self.loadfilebtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.loadfilebtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")

        self.horizontalLayout.addWidget(self.loadfilebtn)

        self.startscoringbtn = QPushButton(self.layoutWidget2)
        self.startscoringbtn.setObjectName(u"startscoringbtn")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Ignored)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.startscoringbtn.sizePolicy().hasHeightForWidth())
        self.startscoringbtn.setSizePolicy(sizePolicy1)
        self.startscoringbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.startscoringbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")

        self.horizontalLayout.addWidget(self.startscoringbtn)

        self.resetdata_btn = QPushButton(self.dataimportpage)
        self.resetdata_btn.setObjectName(u"resetdata_btn")
        self.resetdata_btn.setGeometry(QRect(1230, 10, 131, 39))
        sizePolicy.setHeightForWidth(self.resetdata_btn.sizePolicy().hasHeightForWidth())
        self.resetdata_btn.setSizePolicy(sizePolicy)
        self.resetdata_btn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.resetdata_btn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")
        self.resethistory_btn = QPushButton(self.dataimportpage)
        self.resethistory_btn.setObjectName(u"resethistory_btn")
        self.resethistory_btn.setGeometry(QRect(1090, 10, 131, 39))
        sizePolicy.setHeightForWidth(self.resethistory_btn.sizePolicy().hasHeightForWidth())
        self.resethistory_btn.setSizePolicy(sizePolicy)
        self.resethistory_btn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.resethistory_btn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")
        self.stackedWidget.addWidget(self.dataimportpage)
        self.scoringpage = QWidget()
        self.scoringpage.setObjectName(u"scoringpage")
        self.weights = QGroupBox(self.scoringpage)
        self.weights.setObjectName(u"weights")
        self.weights.setGeometry(QRect(20, 10, 1351, 161))
        self.weights.setStyleSheet(u"QGroupBox {\n"
"    border: 1px solid rgb(220, 225, 227);\n"
"    border-radius: 6px;\n"
"    margin-top: 12px;\n"
"    padding-top: 20px;\n"
"    font-weight: bold;\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto medium\";\n"
"}\n"
"\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    subcontrol-position: top left;\n"
"    padding: 0 8px;\n"
"    color: rgb(13, 110, 108); \n"
"    font-size: 13px;\n"
"}")
        self.layoutWidget3 = QWidget(self.weights)
        self.layoutWidget3.setObjectName(u"layoutWidget3")
        self.layoutWidget3.setGeometry(QRect(10, 20, 1331, 131))
        self.verticalLayout = QVBoxLayout(self.layoutWidget3)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.freqlabel = QLabel(self.layoutWidget3)
        self.freqlabel.setObjectName(u"freqlabel")
        self.freqlabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_2.addWidget(self.freqlabel)

        self.frequencyweight = QDoubleSpinBox(self.layoutWidget3)
        self.frequencyweight.setObjectName(u"frequencyweight")
        self.frequencyweight.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")
        self.frequencyweight.setWrapping(False)
        self.frequencyweight.setFrame(True)
        self.frequencyweight.setReadOnly(False)
        self.frequencyweight.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.PlusMinus)
        self.frequencyweight.setMaximum(1.000000000000000)
        self.frequencyweight.setSingleStep(0.100000000000000)

        self.horizontalLayout_2.addWidget(self.frequencyweight)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.perlabel = QLabel(self.layoutWidget3)
        self.perlabel.setObjectName(u"perlabel")
        self.perlabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_3.addWidget(self.perlabel)

        self.periodicityweight = QDoubleSpinBox(self.layoutWidget3)
        self.periodicityweight.setObjectName(u"periodicityweight")
        self.periodicityweight.setStyleSheet(u"\n"
"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")
        self.periodicityweight.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.PlusMinus)
        self.periodicityweight.setMaximum(1.000000000000000)
        self.periodicityweight.setSingleStep(0.100000000000000)

        self.horizontalLayout_3.addWidget(self.periodicityweight)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.reglabel = QLabel(self.layoutWidget3)
        self.reglabel.setObjectName(u"reglabel")
        self.reglabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_4.addWidget(self.reglabel)

        self.regularityweight = QDoubleSpinBox(self.layoutWidget3)
        self.regularityweight.setObjectName(u"regularityweight")
        self.regularityweight.setStyleSheet(u"\n"
"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")
        self.regularityweight.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.PlusMinus)
        self.regularityweight.setMaximum(1.000000000000000)
        self.regularityweight.setSingleStep(0.100000000000000)

        self.horizontalLayout_4.addWidget(self.regularityweight)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        self.parametrs = QGroupBox(self.scoringpage)
        self.parametrs.setObjectName(u"parametrs")
        self.parametrs.setGeometry(QRect(20, 180, 1351, 161))
        self.parametrs.setStyleSheet(u"QGroupBox {\n"
"    border: 1px solid rgb(220, 225, 227);\n"
"    border-radius: 6px;\n"
"    margin-top: 12px;\n"
"    padding-top: 20px;\n"
"    font-weight: bold;\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto medium\";\n"
"}\n"
"\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    subcontrol-position: top left;\n"
"    padding: 0 8px;\n"
"    color: rgb(13, 110, 108); \n"
"    font-size: 13px;\n"
"}")
        self.layoutWidget4 = QWidget(self.parametrs)
        self.layoutWidget4.setObjectName(u"layoutWidget4")
        self.layoutWidget4.setGeometry(QRect(10, 20, 1331, 131))
        self.verticalLayout_2 = QVBoxLayout(self.layoutWidget4)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.targetlabel = QLabel(self.layoutWidget4)
        self.targetlabel.setObjectName(u"targetlabel")
        self.targetlabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_5.addWidget(self.targetlabel)

        self.targetamountweight = QDoubleSpinBox(self.layoutWidget4)
        self.targetamountweight.setObjectName(u"targetamountweight")
        self.targetamountweight.setStyleSheet(u"\n"
"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")
        self.targetamountweight.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.PlusMinus)
        self.targetamountweight.setMaximum(1000.000000000000000)
        self.targetamountweight.setSingleStep(1.000000000000000)
        self.targetamountweight.setValue(8.000000000000000)

        self.horizontalLayout_5.addWidget(self.targetamountweight)


        self.verticalLayout_2.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.highrisklabel = QLabel(self.layoutWidget4)
        self.highrisklabel.setObjectName(u"highrisklabel")
        self.highrisklabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_6.addWidget(self.highrisklabel)

        self.ifhightrisk = QDoubleSpinBox(self.layoutWidget4)
        self.ifhightrisk.setObjectName(u"ifhightrisk")
        self.ifhightrisk.setStyleSheet(u"\n"
"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")
        self.ifhightrisk.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.PlusMinus)
        self.ifhightrisk.setMaximum(100.000000000000000)
        self.ifhightrisk.setSingleStep(1.000000000000000)
        self.ifhightrisk.setValue(60.000000000000000)

        self.horizontalLayout_6.addWidget(self.ifhightrisk)


        self.verticalLayout_2.addLayout(self.horizontalLayout_6)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.mediumrisklabel = QLabel(self.layoutWidget4)
        self.mediumrisklabel.setObjectName(u"mediumrisklabel")
        self.mediumrisklabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_7.addWidget(self.mediumrisklabel)

        self.ifmediumrisk = QDoubleSpinBox(self.layoutWidget4)
        self.ifmediumrisk.setObjectName(u"ifmediumrisk")
        self.ifmediumrisk.setStyleSheet(u"\n"
"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")
        self.ifmediumrisk.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.PlusMinus)
        self.ifmediumrisk.setMaximum(100.000000000000000)
        self.ifmediumrisk.setSingleStep(1.000000000000000)
        self.ifmediumrisk.setValue(35.000000000000000)

        self.horizontalLayout_7.addWidget(self.ifmediumrisk)


        self.verticalLayout_2.addLayout(self.horizontalLayout_7)

        self.savesettingsbtn = QPushButton(self.scoringpage)
        self.savesettingsbtn.setObjectName(u"savesettingsbtn")
        self.savesettingsbtn.setGeometry(QRect(20, 350, 141, 41))
        sizePolicy.setHeightForWidth(self.savesettingsbtn.sizePolicy().hasHeightForWidth())
        self.savesettingsbtn.setSizePolicy(sizePolicy)
        self.savesettingsbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.savesettingsbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")
        self.setdefbtn = QPushButton(self.scoringpage)
        self.setdefbtn.setObjectName(u"setdefbtn")
        self.setdefbtn.setGeometry(QRect(170, 350, 181, 41))
        sizePolicy.setHeightForWidth(self.setdefbtn.sizePolicy().hasHeightForWidth())
        self.setdefbtn.setSizePolicy(sizePolicy)
        self.setdefbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.setdefbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")
        self.stackedWidget.addWidget(self.scoringpage)
        self.customerspage = QWidget()
        self.customerspage.setObjectName(u"customerspage")
        self.filters = QGroupBox(self.customerspage)
        self.filters.setObjectName(u"filters")
        self.filters.setGeometry(QRect(20, 10, 1341, 91))
        self.filters.setStyleSheet(u"QGroupBox {\n"
"    border: 1px solid rgb(220, 225, 227);\n"
"    border-radius: 6px;\n"
"    margin-top: 12px;\n"
"    padding-top: 20px;\n"
"    font-weight: bold;\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto medium\";\n"
"}\n"
"\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    subcontrol-position: top left;\n"
"    padding: 0 8px;\n"
"    color: rgb(13, 110, 108); \n"
"    font-size: 13px;\n"
"}\n"
"")
        self.layoutWidget5 = QWidget(self.filters)
        self.layoutWidget5.setObjectName(u"layoutWidget5")
        self.layoutWidget5.setGeometry(QRect(10, 20, 1321, 31))
        self.horizontalLayout_8 = QHBoxLayout(self.layoutWidget5)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.risklabel = QLabel(self.layoutWidget5)
        self.risklabel.setObjectName(u"risklabel")
        self.risklabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"padding-right: 20px")

        self.horizontalLayout_8.addWidget(self.risklabel)

        self.highcheck = QCheckBox(self.layoutWidget5)
        self.highcheck.setObjectName(u"highcheck")
        self.highcheck.setStyleSheet(u"QCheckBox {\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto light\";\n"
"    spacing: 8px;\n"
"	padding-right: 20px;\n"
"\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 1.5px solid rgb(200, 207, 210);\n"
"    border-radius: 3px;\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QCheckBox::indicator:hover {\n"
"    background-color: rgb(230, 237, 239);\n"
"    border-color: rgb(13, 110, 108);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    border-color: rgb(13, 110, 108);\n"
"    image: url(:/res/check.svg); \n"
"}")
        self.highcheck.setChecked(True)
        self.highcheck.setTristate(False)

        self.horizontalLayout_8.addWidget(self.highcheck)

        self.mediumcheck = QCheckBox(self.layoutWidget5)
        self.mediumcheck.setObjectName(u"mediumcheck")
        self.mediumcheck.setStyleSheet(u"QCheckBox {\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto light\";\n"
"    spacing: 8px;\n"
"	padding-right: 20px;\n"
"\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 1.5px solid rgb(200, 207, 210);\n"
"    border-radius: 3px;\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QCheckBox::indicator:hover {\n"
"    background-color: rgb(230, 237, 239);\n"
"    border-color: rgb(13, 110, 108);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    border-color: rgb(13, 110, 108);\n"
"    image: url(:/res/check.svg); \n"
"}")
        self.mediumcheck.setChecked(True)

        self.horizontalLayout_8.addWidget(self.mediumcheck)

        self.lowcheck = QCheckBox(self.layoutWidget5)
        self.lowcheck.setObjectName(u"lowcheck")
        self.lowcheck.setStyleSheet(u"QCheckBox {\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto light\";\n"
"    spacing: 8px;\n"
"	padding-right: 20px;\n"
"\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 1.5px solid rgb(200, 207, 210);\n"
"    border-radius: 3px;\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QCheckBox::indicator:hover {\n"
"    background-color: rgb(230, 237, 239);\n"
"    border-color: rgb(13, 110, 108);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    border-color: rgb(13, 110, 108);\n"
"    image: url(:/res/check.svg); \n"
"}")
        self.lowcheck.setChecked(True)

        self.horizontalLayout_8.addWidget(self.lowcheck)

        self.searchlabel = QLabel(self.layoutWidget5)
        self.searchlabel.setObjectName(u"searchlabel")
        self.searchlabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_8.addWidget(self.searchlabel)

        self.customersearch = QLineEdit(self.layoutWidget5)
        self.customersearch.setObjectName(u"customersearch")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.customersearch.sizePolicy().hasHeightForWidth())
        self.customersearch.setSizePolicy(sizePolicy2)
        self.customersearch.setStyleSheet(u"\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")

        self.horizontalLayout_8.addWidget(self.customersearch)

        self.layoutWidget_4 = QWidget(self.filters)
        self.layoutWidget_4.setObjectName(u"layoutWidget_4")
        self.layoutWidget_4.setGeometry(QRect(10, 50, 1321, 31))
        self.horizontalLayout_12 = QHBoxLayout(self.layoutWidget_4)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.label_11 = QLabel(self.layoutWidget_4)
        self.label_11.setObjectName(u"label_11")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.label_11.sizePolicy().hasHeightForWidth())
        self.label_11.setSizePolicy(sizePolicy3)
        self.label_11.setMinimumSize(QSize(0, 0))
        self.label_11.setMaximumSize(QSize(50, 16777215))
        self.label_11.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"border:none;")

        self.horizontalLayout_12.addWidget(self.label_11)

        self.label_18 = QLabel(self.layoutWidget_4)
        self.label_18.setObjectName(u"label_18")
        sizePolicy3.setHeightForWidth(self.label_18.sizePolicy().hasHeightForWidth())
        self.label_18.setSizePolicy(sizePolicy3)
        self.label_18.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"border:none;")

        self.horizontalLayout_12.addWidget(self.label_18)

        self.totalfrom = QDoubleSpinBox(self.layoutWidget_4)
        self.totalfrom.setObjectName(u"totalfrom")
        sizePolicy3.setHeightForWidth(self.totalfrom.sizePolicy().hasHeightForWidth())
        self.totalfrom.setSizePolicy(sizePolicy3)
        self.totalfrom.setMinimumSize(QSize(100, 0))
        self.totalfrom.setMaximumSize(QSize(150, 16777215))
        self.totalfrom.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")

        self.horizontalLayout_12.addWidget(self.totalfrom)

        self.label_19 = QLabel(self.layoutWidget_4)
        self.label_19.setObjectName(u"label_19")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.label_19.sizePolicy().hasHeightForWidth())
        self.label_19.setSizePolicy(sizePolicy4)
        self.label_19.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"border:none;")

        self.horizontalLayout_12.addWidget(self.label_19)

        self.totalto = QDoubleSpinBox(self.layoutWidget_4)
        self.totalto.setObjectName(u"totalto")
        sizePolicy3.setHeightForWidth(self.totalto.sizePolicy().hasHeightForWidth())
        self.totalto.setSizePolicy(sizePolicy3)
        self.totalto.setMinimumSize(QSize(100, 0))
        self.totalto.setMaximumSize(QSize(150, 16777215))
        self.totalto.setBaseSize(QSize(0, 0))
        self.totalto.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")

        self.horizontalLayout_12.addWidget(self.totalto)

        self.lastactivitycheck = QCheckBox(self.layoutWidget_4)
        self.lastactivitycheck.setObjectName(u"lastactivitycheck")
        sizePolicy3.setHeightForWidth(self.lastactivitycheck.sizePolicy().hasHeightForWidth())
        self.lastactivitycheck.setSizePolicy(sizePolicy3)
        self.lastactivitycheck.setStyleSheet(u"QCheckBox {\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto light\";\n"
"    spacing: 8px;\n"
"	padding-right: 10px;\n"
"	padding-left: 50px;\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 1.5px solid rgb(200, 207, 210);\n"
"    border-radius: 3px;\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QCheckBox::indicator:hover {\n"
"    background-color: rgb(230, 237, 239);\n"
"    border-color: rgb(13, 110, 108);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    border-color: rgb(13, 110, 108);\n"
"    image: url(:/res/check.svg); \n"
"}")
        self.lastactivitycheck.setChecked(True)
        self.lastactivitycheck.setTristate(False)

        self.horizontalLayout_12.addWidget(self.lastactivitycheck)

        self.label_20 = QLabel(self.layoutWidget_4)
        self.label_20.setObjectName(u"label_20")
        sizePolicy4.setHeightForWidth(self.label_20.sizePolicy().hasHeightForWidth())
        self.label_20.setSizePolicy(sizePolicy4)
        self.label_20.setMinimumSize(QSize(1, 0))
        self.label_20.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"border:none;")

        self.horizontalLayout_12.addWidget(self.label_20)

        self.datefrom = QDateEdit(self.layoutWidget_4)
        self.datefrom.setObjectName(u"datefrom")
        sizePolicy3.setHeightForWidth(self.datefrom.sizePolicy().hasHeightForWidth())
        self.datefrom.setSizePolicy(sizePolicy3)
        self.datefrom.setStyleSheet(u"\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")
        self.datefrom.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.UpDownArrows)

        self.horizontalLayout_12.addWidget(self.datefrom)

        self.label_21 = QLabel(self.layoutWidget_4)
        self.label_21.setObjectName(u"label_21")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.label_21.sizePolicy().hasHeightForWidth())
        self.label_21.setSizePolicy(sizePolicy5)
        self.label_21.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"border:none;")

        self.horizontalLayout_12.addWidget(self.label_21)

        self.dateto_3 = QDateEdit(self.layoutWidget_4)
        self.dateto_3.setObjectName(u"dateto_3")
        sizePolicy3.setHeightForWidth(self.dateto_3.sizePolicy().hasHeightForWidth())
        self.dateto_3.setSizePolicy(sizePolicy3)
        self.dateto_3.setStyleSheet(u"\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")
        self.dateto_3.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.UpDownArrows)

        self.horizontalLayout_12.addWidget(self.dateto_3)

        self.applybtn_2 = QPushButton(self.layoutWidget_4)
        self.applybtn_2.setObjectName(u"applybtn_2")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.applybtn_2.sizePolicy().hasHeightForWidth())
        self.applybtn_2.setSizePolicy(sizePolicy6)
        self.applybtn_2.setMinimumSize(QSize(100, 0))
        self.applybtn_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.applybtn_2.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")

        self.horizontalLayout_12.addWidget(self.applybtn_2)

        self.resetbtn_2 = QPushButton(self.layoutWidget_4)
        self.resetbtn_2.setObjectName(u"resetbtn_2")
        sizePolicy6.setHeightForWidth(self.resetbtn_2.sizePolicy().hasHeightForWidth())
        self.resetbtn_2.setSizePolicy(sizePolicy6)
        self.resetbtn_2.setMinimumSize(QSize(100, 0))
        self.resetbtn_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.resetbtn_2.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")

        self.horizontalLayout_12.addWidget(self.resetbtn_2)

        self.customerstable = QTableWidget(self.customerspage)
        self.customerstable.setObjectName(u"customerstable")
        self.customerstable.setGeometry(QRect(20, 110, 1341, 661))
        self.customerstable.setStyleSheet(u"QTableWidget {\n"
"    border: 1px solid rgb(220, 225, 227);\n"
"    border-radius: 6px;\n"
"    gridline-color: rgb(230, 235, 237);\n"
"    color: rgb(33, 37, 41);\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: rgb(220, 225, 227); \n"
"    color: rgb(33, 37, 41);\n"
"    border: none;\n"
"}\n"
"\n"
"QTableWidget::item {\n"
"    padding: 8px;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: rgb(240, 245, 246);\n"
"    color: rgb(33, 37, 41);\n"
"    padding: 10px;\n"
"    border: none;\n"
"    border-bottom: 2px solid rgb(13, 110, 108);\n"
"    font-weight: bold;\n"
"}")
        self.transactionbtn = QPushButton(self.customerspage)
        self.transactionbtn.setObjectName(u"transactionbtn")
        self.transactionbtn.setGeometry(QRect(1150, 780, 101, 31))
        sizePolicy.setHeightForWidth(self.transactionbtn.sizePolicy().hasHeightForWidth())
        self.transactionbtn.setSizePolicy(sizePolicy)
        self.transactionbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.transactionbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")
        self.exportbtn = QPushButton(self.customerspage)
        self.exportbtn.setObjectName(u"exportbtn")
        self.exportbtn.setGeometry(QRect(1260, 780, 101, 31))
        sizePolicy.setHeightForWidth(self.exportbtn.sizePolicy().hasHeightForWidth())
        self.exportbtn.setSizePolicy(sizePolicy)
        self.exportbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.exportbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")
        self.stackedWidget.addWidget(self.customerspage)
        self.riskreportspage = QWidget()
        self.riskreportspage.setObjectName(u"riskreportspage")
        self.label_16 = QLabel(self.riskreportspage)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setGeometry(QRect(20, 100, 211, 26))
        self.label_16.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")
        self.customerstable_2 = QTableWidget(self.riskreportspage)
        self.customerstable_2.setObjectName(u"customerstable_2")
        self.customerstable_2.setGeometry(QRect(20, 130, 1341, 641))
        self.customerstable_2.setStyleSheet(u"QTableWidget {\n"
"    border: 1px solid rgb(220, 225, 227);\n"
"    border-radius: 6px;\n"
"    gridline-color: rgb(230, 235, 237);\n"
"    color: rgb(33, 37, 41);\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: rgb(220, 225, 227); \n"
"    color: rgb(33, 37, 41);\n"
"    border: none;\n"
"}\n"
"\n"
"QTableWidget::item {\n"
"    padding: 8px;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: rgb(240, 245, 246);\n"
"    color: rgb(33, 37, 41);\n"
"    padding: 10px;\n"
"    border: none;\n"
"    border-bottom: 2px solid rgb(13, 110, 108);\n"
"    font-weight: bold;\n"
"}")
        self.exportbtn_2 = QPushButton(self.riskreportspage)
        self.exportbtn_2.setObjectName(u"exportbtn_2")
        self.exportbtn_2.setGeometry(QRect(1260, 780, 101, 31))
        sizePolicy.setHeightForWidth(self.exportbtn_2.sizePolicy().hasHeightForWidth())
        self.exportbtn_2.setSizePolicy(sizePolicy)
        self.exportbtn_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.exportbtn_2.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")
        self.filters_2 = QGroupBox(self.riskreportspage)
        self.filters_2.setObjectName(u"filters_2")
        self.filters_2.setGeometry(QRect(20, 10, 1341, 91))
        self.filters_2.setStyleSheet(u"QGroupBox {\n"
"    border: 1px solid rgb(220, 225, 227);\n"
"    border-radius: 6px;\n"
"    margin-top: 12px;\n"
"    padding-top: 20px;\n"
"    font-weight: bold;\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto medium\";\n"
"}\n"
"\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    subcontrol-position: top left;\n"
"    padding: 0 8px;\n"
"    color: rgb(13, 110, 108); \n"
"    font-size: 13px;\n"
"}\n"
"")
        self.layoutWidget_2 = QWidget(self.filters_2)
        self.layoutWidget_2.setObjectName(u"layoutWidget_2")
        self.layoutWidget_2.setGeometry(QRect(10, 20, 1321, 31))
        self.horizontalLayout_9 = QHBoxLayout(self.layoutWidget_2)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.risklabel_2 = QLabel(self.layoutWidget_2)
        self.risklabel_2.setObjectName(u"risklabel_2")
        self.risklabel_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"padding-right: 20px")

        self.horizontalLayout_9.addWidget(self.risklabel_2)

        self.highcheck_2 = QCheckBox(self.layoutWidget_2)
        self.highcheck_2.setObjectName(u"highcheck_2")
        self.highcheck_2.setStyleSheet(u"QCheckBox {\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto light\";\n"
"    spacing: 8px;\n"
"	padding-right: 20px;\n"
"\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 1.5px solid rgb(200, 207, 210);\n"
"    border-radius: 3px;\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QCheckBox::indicator:hover {\n"
"    background-color: rgb(230, 237, 239);\n"
"    border-color: rgb(13, 110, 108);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    border-color: rgb(13, 110, 108);\n"
"    image: url(:/res/check.svg); \n"
"}")
        self.highcheck_2.setChecked(True)
        self.highcheck_2.setTristate(False)

        self.horizontalLayout_9.addWidget(self.highcheck_2)

        self.mediumcheck_2 = QCheckBox(self.layoutWidget_2)
        self.mediumcheck_2.setObjectName(u"mediumcheck_2")
        self.mediumcheck_2.setStyleSheet(u"QCheckBox {\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto light\";\n"
"    spacing: 8px;\n"
"	padding-right: 20px;\n"
"\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 1.5px solid rgb(200, 207, 210);\n"
"    border-radius: 3px;\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QCheckBox::indicator:hover {\n"
"    background-color: rgb(230, 237, 239);\n"
"    border-color: rgb(13, 110, 108);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    border-color: rgb(13, 110, 108);\n"
"    image: url(:/res/check.svg); \n"
"}")
        self.mediumcheck_2.setChecked(True)

        self.horizontalLayout_9.addWidget(self.mediumcheck_2)

        self.lowcheck_2 = QCheckBox(self.layoutWidget_2)
        self.lowcheck_2.setObjectName(u"lowcheck_2")
        self.lowcheck_2.setStyleSheet(u"QCheckBox {\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto light\";\n"
"    spacing: 8px;\n"
"	padding-right: 20px;\n"
"\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 1.5px solid rgb(200, 207, 210);\n"
"    border-radius: 3px;\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QCheckBox::indicator:hover {\n"
"    background-color: rgb(230, 237, 239);\n"
"    border-color: rgb(13, 110, 108);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    border-color: rgb(13, 110, 108);\n"
"    image: url(:/res/check.svg); \n"
"}")
        self.lowcheck_2.setChecked(True)

        self.horizontalLayout_9.addWidget(self.lowcheck_2)

        self.searchlabel_2 = QLabel(self.layoutWidget_2)
        self.searchlabel_2.setObjectName(u"searchlabel_2")
        self.searchlabel_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_9.addWidget(self.searchlabel_2)

        self.customersearch_2 = QLineEdit(self.layoutWidget_2)
        self.customersearch_2.setObjectName(u"customersearch_2")
        sizePolicy2.setHeightForWidth(self.customersearch_2.sizePolicy().hasHeightForWidth())
        self.customersearch_2.setSizePolicy(sizePolicy2)
        self.customersearch_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_9.addWidget(self.customersearch_2)

        self.layoutWidget_5 = QWidget(self.filters_2)
        self.layoutWidget_5.setObjectName(u"layoutWidget_5")
        self.layoutWidget_5.setGeometry(QRect(10, 50, 1321, 31))
        self.horizontalLayout_13 = QHBoxLayout(self.layoutWidget_5)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.label_12 = QLabel(self.layoutWidget_5)
        self.label_12.setObjectName(u"label_12")
        sizePolicy3.setHeightForWidth(self.label_12.sizePolicy().hasHeightForWidth())
        self.label_12.setSizePolicy(sizePolicy3)
        self.label_12.setMinimumSize(QSize(0, 0))
        self.label_12.setMaximumSize(QSize(50, 16777215))
        self.label_12.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.label_12)

        self.label_22 = QLabel(self.layoutWidget_5)
        self.label_22.setObjectName(u"label_22")
        sizePolicy3.setHeightForWidth(self.label_22.sizePolicy().hasHeightForWidth())
        self.label_22.setSizePolicy(sizePolicy3)
        self.label_22.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.label_22)

        self.totalfrom_2 = QDoubleSpinBox(self.layoutWidget_5)
        self.totalfrom_2.setObjectName(u"totalfrom_2")
        sizePolicy3.setHeightForWidth(self.totalfrom_2.sizePolicy().hasHeightForWidth())
        self.totalfrom_2.setSizePolicy(sizePolicy3)
        self.totalfrom_2.setMinimumSize(QSize(100, 0))
        self.totalfrom_2.setMaximumSize(QSize(150, 16777215))
        self.totalfrom_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.totalfrom_2)

        self.label_23 = QLabel(self.layoutWidget_5)
        self.label_23.setObjectName(u"label_23")
        sizePolicy4.setHeightForWidth(self.label_23.sizePolicy().hasHeightForWidth())
        self.label_23.setSizePolicy(sizePolicy4)
        self.label_23.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.label_23)

        self.totalto_2 = QDoubleSpinBox(self.layoutWidget_5)
        self.totalto_2.setObjectName(u"totalto_2")
        sizePolicy3.setHeightForWidth(self.totalto_2.sizePolicy().hasHeightForWidth())
        self.totalto_2.setSizePolicy(sizePolicy3)
        self.totalto_2.setMinimumSize(QSize(100, 0))
        self.totalto_2.setMaximumSize(QSize(150, 16777215))
        self.totalto_2.setBaseSize(QSize(0, 0))
        self.totalto_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"padding-right: 50px;")

        self.horizontalLayout_13.addWidget(self.totalto_2)

        self.lastactivitycheck_2 = QCheckBox(self.layoutWidget_5)
        self.lastactivitycheck_2.setObjectName(u"lastactivitycheck_2")
        sizePolicy3.setHeightForWidth(self.lastactivitycheck_2.sizePolicy().hasHeightForWidth())
        self.lastactivitycheck_2.setSizePolicy(sizePolicy3)
        self.lastactivitycheck_2.setStyleSheet(u"QCheckBox {\n"
"    color: rgb(33, 37, 41);\n"
"	font: 11pt \"Roboto light\";\n"
"    spacing: 8px;\n"
"	padding-right: 10px;\n"
"	padding-left: 50px;\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 1.5px solid rgb(200, 207, 210);\n"
"    border-radius: 3px;\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QCheckBox::indicator:hover {\n"
"    background-color: rgb(230, 237, 239);\n"
"    border-color: rgb(13, 110, 108);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    border-color: rgb(13, 110, 108);\n"
"    image: url(:/res/check.svg); \n"
"}")
        self.lastactivitycheck_2.setChecked(True)
        self.lastactivitycheck_2.setTristate(False)

        self.horizontalLayout_13.addWidget(self.lastactivitycheck_2)

        self.label_24 = QLabel(self.layoutWidget_5)
        self.label_24.setObjectName(u"label_24")
        sizePolicy4.setHeightForWidth(self.label_24.sizePolicy().hasHeightForWidth())
        self.label_24.setSizePolicy(sizePolicy4)
        self.label_24.setMinimumSize(QSize(1, 0))
        self.label_24.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.label_24)

        self.datefrom_2 = QDateEdit(self.layoutWidget_5)
        self.datefrom_2.setObjectName(u"datefrom_2")
        sizePolicy3.setHeightForWidth(self.datefrom_2.sizePolicy().hasHeightForWidth())
        self.datefrom_2.setSizePolicy(sizePolicy3)
        self.datefrom_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.datefrom_2)

        self.label_25 = QLabel(self.layoutWidget_5)
        self.label_25.setObjectName(u"label_25")
        sizePolicy5.setHeightForWidth(self.label_25.sizePolicy().hasHeightForWidth())
        self.label_25.setSizePolicy(sizePolicy5)
        self.label_25.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.label_25)

        self.dateto_4 = QDateEdit(self.layoutWidget_5)
        self.dateto_4.setObjectName(u"dateto_4")
        sizePolicy3.setHeightForWidth(self.dateto_4.sizePolicy().hasHeightForWidth())
        self.dateto_4.setSizePolicy(sizePolicy3)
        self.dateto_4.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.dateto_4)

        self.applybtn_3 = QPushButton(self.layoutWidget_5)
        self.applybtn_3.setObjectName(u"applybtn_3")
        sizePolicy6.setHeightForWidth(self.applybtn_3.sizePolicy().hasHeightForWidth())
        self.applybtn_3.setSizePolicy(sizePolicy6)
        self.applybtn_3.setMinimumSize(QSize(100, 0))
        self.applybtn_3.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.applybtn_3.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")

        self.horizontalLayout_13.addWidget(self.applybtn_3)

        self.resetbtn_3 = QPushButton(self.layoutWidget_5)
        self.resetbtn_3.setObjectName(u"resetbtn_3")
        sizePolicy6.setHeightForWidth(self.resetbtn_3.sizePolicy().hasHeightForWidth())
        self.resetbtn_3.setSizePolicy(sizePolicy6)
        self.resetbtn_3.setMinimumSize(QSize(100, 0))
        self.resetbtn_3.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.resetbtn_3.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")

        self.horizontalLayout_13.addWidget(self.resetbtn_3)

        self.stackedWidget.addWidget(self.riskreportspage)
        self.administrationpage = QWidget()
        self.administrationpage.setObjectName(u"administrationpage")
        self.label_17 = QLabel(self.administrationpage)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setGeometry(QRect(20, 0, 211, 26))
        self.label_17.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")
        self.adduserbtn = QPushButton(self.administrationpage)
        self.adduserbtn.setObjectName(u"adduserbtn")
        self.adduserbtn.setGeometry(QRect(20, 30, 161, 41))
        sizePolicy.setHeightForWidth(self.adduserbtn.sizePolicy().hasHeightForWidth())
        self.adduserbtn.setSizePolicy(sizePolicy)
        self.adduserbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.adduserbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")
        self.deleteuserbtn = QPushButton(self.administrationpage)
        self.deleteuserbtn.setObjectName(u"deleteuserbtn")
        self.deleteuserbtn.setGeometry(QRect(190, 30, 151, 41))
        sizePolicy.setHeightForWidth(self.deleteuserbtn.sizePolicy().hasHeightForWidth())
        self.deleteuserbtn.setSizePolicy(sizePolicy)
        self.deleteuserbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.deleteuserbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"")
        self.userstable = QTableWidget(self.administrationpage)
        self.userstable.setObjectName(u"userstable")
        self.userstable.setGeometry(QRect(20, 80, 1341, 731))
        self.userstable.setStyleSheet(u"QTableWidget {\n"
"    border: 1px solid rgb(220, 225, 227);\n"
"    border-radius: 6px;\n"
"    background-color: rgb(255, 255, 255);\n"
"    gridline-color: rgb(230, 235, 237);\n"
"    selection-background-color: rgb(230, 245, 245); \n"
"    selection-color: rgb(33, 37, 41); \n"
"    alternate-background-color: rgb(248, 250, 251); \n"
"}\n"
"\n"
"\n"
"QTableWidget::item:focus {\n"
"    border: none;\n"
"    outline: none;\n"
"}\n"
"\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: rgb(230, 245, 245);\n"
"    color: rgb(33, 37, 41);\n"
"    border: none;\n"
"}\n"
"\n"
"\n"
"QTableWidget::item {\n"
"    border: none;\n"
"    padding: 8px;\n"
"    color: rgb(33, 37, 41);\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"\n"
"QHeaderView::section {\n"
"    background-color: rgb(240, 245, 246);\n"
"    color: rgb(33, 37, 41);\n"
"    padding: 10px;\n"
"    border: none;\n"
"    border-bottom: 2px solid rgb(13, 110, 108);\n"
"    font-weight: bold;\n"
"    font-size: 13px;\n"
"}")
        self.stackedWidget.addWidget(self.administrationpage)
        self.dataimportwindow = QPushButton(self.centralwidget)
        self.buttonGroup = QButtonGroup(admin_window)
        self.buttonGroup.setObjectName(u"buttonGroup")
        self.buttonGroup.addButton(self.dataimportwindow)
        self.dataimportwindow.setObjectName(u"dataimportwindow")
        self.dataimportwindow.setGeometry(QRect(20, 100, 191, 51))
        self.dataimportwindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.dataimportwindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(63, 160, 158);\n"
"color: rgb(255, 255, 255);\n"
"}")
        icon = QIcon()
        icon.addFile(u":/res/upload.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.dataimportwindow.setIcon(icon)
        self.dataimportwindow.setCheckable(True)
        self.dataimportwindow.setChecked(True)
        self.scoringwindow = QPushButton(self.centralwidget)
        self.buttonGroup.addButton(self.scoringwindow)
        self.scoringwindow.setObjectName(u"scoringwindow")
        self.scoringwindow.setGeometry(QRect(20, 170, 191, 51))
        self.scoringwindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.scoringwindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(63, 160, 158);\n"
"color: rgb(255, 255, 255);\n"
"}")
        icon1 = QIcon()
        icon1.addFile(u":/res/score.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.scoringwindow.setIcon(icon1)
        self.scoringwindow.setCheckable(True)
        self.customerswindow = QPushButton(self.centralwidget)
        self.buttonGroup.addButton(self.customerswindow)
        self.customerswindow.setObjectName(u"customerswindow")
        self.customerswindow.setGeometry(QRect(20, 240, 191, 51))
        self.customerswindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.customerswindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(63, 160, 158);\n"
"color: rgb(255, 255, 255);\n"
"}")
        icon2 = QIcon()
        icon2.addFile(u":/res/clients.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.customerswindow.setIcon(icon2)
        self.customerswindow.setCheckable(True)
        self.riskreportswindow = QPushButton(self.centralwidget)
        self.buttonGroup.addButton(self.riskreportswindow)
        self.riskreportswindow.setObjectName(u"riskreportswindow")
        self.riskreportswindow.setGeometry(QRect(20, 310, 191, 51))
        self.riskreportswindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.riskreportswindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(63, 160, 158);\n"
"color: rgb(255, 255, 255);\n"
"}")
        icon3 = QIcon()
        icon3.addFile(u":/res/otchet.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.riskreportswindow.setIcon(icon3)
        self.riskreportswindow.setCheckable(True)
        self.adminwindow = QPushButton(self.centralwidget)
        self.buttonGroup.addButton(self.adminwindow)
        self.adminwindow.setObjectName(u"adminwindow")
        self.adminwindow.setGeometry(QRect(20, 380, 191, 51))
        self.adminwindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.adminwindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(63, 160, 158);\n"
"color: rgb(255, 255, 255);\n"
"}")
        icon4 = QIcon()
        icon4.addFile(u":/res/admin.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.adminwindow.setIcon(icon4)
        self.adminwindow.setCheckable(True)
        self.aiwindow = QPushButton(self.centralwidget)
        self.aiwindow.setObjectName(u"aiwindow")
        self.aiwindow.setGeometry(QRect(20, 830, 191, 51))
        self.aiwindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.aiwindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(63, 160, 158);\n"
"color: rgb(255, 255, 255);\n"
"}")
        icon5 = QIcon()
        icon5.addFile(u":/res/ai.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.aiwindow.setIcon(icon5)
        self.aiwindow.setCheckable(False)
        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(-10, 0, 1721, 81))
        self.frame.setAutoFillBackground(False)
        self.frame.setStyleSheet(u"QFrame#frame {\n"
"    background-color: rgb(255, 255, 255);\n"
"    border: 1px solid rgb(220, 225, 227);\n"
"    border-radius: 6px;\n"
"}")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.name = QLabel(self.frame)
        self.name.setObjectName(u"name")
        self.name.setGeometry(QRect(70, 20, 511, 41))
        self.name.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 20pt \"Roboto medium\";\n"
"color: black;\n"
"")
        self.Logo = QLabel(self.frame)
        self.Logo.setObjectName(u"Logo")
        self.Logo.setGeometry(QRect(20, 20, 41, 41))
        self.Logo.setStyleSheet(u"background-color: rgba(255, 255, 255, 0);")
        self.Logo.setPixmap(QPixmap(u":/res/Logo.svg"))
        self.Logo.setScaledContents(True)
        self.logout_btn = QPushButton(self.frame)
        self.logout_btn.setObjectName(u"logout_btn")
        self.logout_btn.setGeometry(QRect(1560, 20, 41, 41))
        self.logout_btn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.logout_btn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(255, 255,255);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(23, 120, 118);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(43, 140, 138);\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(63, 160, 158);\n"
"color: rgb(255, 255, 255);\n"
"}")
        icon6 = QIcon()
        icon6.addFile(u":/res/logout.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.logout_btn.setIcon(icon6)
        self.logout_btn.setCheckable(False)
        admin_window.setCentralWidget(self.centralwidget)
        self.adminwindow.raise_()
        self.scoringwindow.raise_()
        self.riskreportswindow.raise_()
        self.customerswindow.raise_()
        self.dataimportwindow.raise_()
        self.aiwindow.raise_()
        self.stackedWidget.raise_()
        self.frame.raise_()

        self.retranslateUi(admin_window)

        self.stackedWidget.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(admin_window)
    # setupUi

    def retranslateUi(self, admin_window):
        admin_window.setWindowTitle(QCoreApplication.translate("admin_window", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("admin_window", u"\u041f\u043e\u0434\u0434\u0435\u0440\u0436\u0438\u0432\u0430\u0435\u043c\u044b\u0435 \u0444\u0430\u0439\u043b\u044b: .csv (\u0440\u0430\u0437\u0434\u0435\u043b\u0451\u043d\u043d\u044b\u0435 \u0437\u0430\u043f\u044f\u0442\u043e\u0439, \u0442\u043e\u0447\u043a\u043e\u0439 \u0441 \u0437\u0430\u043f\u044f\u0442\u043e\u0439).", None))
        self.label_2.setText(QCoreApplication.translate("admin_window", u"\u041d\u0435\u043e\u0431\u0445\u043e\u0434\u0438\u043c\u044b\u0435 \u0441\u0442\u043e\u043b\u0431\u0446\u044b: customer_id, name, txn_date, amount, txn_type, txn_ref.", None))
        self.label_3.setText(QCoreApplication.translate("admin_window", u"\u041f\u043e\u0441\u043b\u0435 \u0437\u0430\u0433\u0440\u0443\u0437\u043a\u0438 \u0444\u0430\u0439\u043b\u0430, \u043d\u0430\u0436\u043c\u0438\u0442\u0435 \"\u0417\u0430\u043f\u0443\u0441\u0442\u0438\u0442\u044c \u0441\u043a\u043e\u0440\u0438\u043d\u0433\" \u0434\u043b\u044f \u043f\u043e\u0434\u0441\u0447\u0451\u0442\u0430 \u0440\u0438\u0441\u043a\u0430 \u043e\u0442\u0442\u043e\u043a\u0430.", None))
        self.historylabel.setText(QCoreApplication.translate("admin_window", u"\u0418\u0441\u0442\u043e\u0440\u0438\u044f \u0437\u0430\u0433\u0440\u0443\u0437\u043e\u043a:", None))
        self.loadfilebtn.setText(QCoreApplication.translate("admin_window", u"\u0417\u0430\u0433\u0440\u0443\u0437\u0438\u0442\u044c \u0444\u0430\u0439\u043b", None))
        self.startscoringbtn.setText(QCoreApplication.translate("admin_window", u"\u0417\u0430\u043f\u0443\u0441\u0442\u0438\u0442\u044c \u0441\u043a\u043e\u0440\u0438\u043d\u0433", None))
        self.resetdata_btn.setText(QCoreApplication.translate("admin_window", u"\u041e\u0447\u0438\u0441\u0442\u0438\u0442\u044c \u0434\u0430\u043d\u043d\u044b\u0435", None))
        self.resethistory_btn.setText(QCoreApplication.translate("admin_window", u"\u041e\u0447\u0438\u0441\u0442\u0438\u0442\u044c \u0438\u0441\u0442\u043e\u0440\u0438\u044e", None))
        self.weights.setTitle(QCoreApplication.translate("admin_window", u"\u0412\u0435\u0441 \u043a\u0440\u0438\u0442\u0435\u0440\u0438\u0435\u0432", None))
        self.freqlabel.setText(QCoreApplication.translate("admin_window", u"\u0427\u0430\u0441\u0442\u043e\u0442\u0430 \u0442\u0440\u0430\u043d\u0437\u0430\u043a\u0446\u0438\u0439 (\u0432 \u043c\u0435\u0441\u044f\u0446):", None))
        self.perlabel.setText(QCoreApplication.translate("admin_window", u"\u041f\u0435\u0440\u0438\u043e\u0434\u0438\u0447\u043d\u043e\u0441\u0442\u044c (\u0441\u043e\u0431\u043b\u044e\u0434\u0435\u043d\u0438\u0435 \u0440\u0438\u0442\u043c\u0430 \u0441\u043e\u0431\u043b\u044e\u0434\u0435\u043d\u0438\u0435 \u043f\u0440\u0438\u0432\u044b\u0447\u043d\u043e\u0433\u043e \u0440\u0438\u0442\u043c\u0430)", None))
        self.reglabel.setText(QCoreApplication.translate("admin_window", u"\u0420\u0435\u0433\u0443\u043b\u044f\u0440\u043d\u043e\u0441\u0442\u044c (\u0441\u0442\u0430\u0431\u0438\u043b\u044c\u043d\u044b\u0435 \u0438\u043d\u0442\u0435\u0440\u0432\u0430\u043b\u044b \u043c\u0435\u0436\u0434\u0443 \u0430\u043a\u0442\u0438\u0432\u043d\u043e\u0441\u0442\u044c\u044e)", None))
        self.parametrs.setTitle(QCoreApplication.translate("admin_window", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b", None))
        self.targetlabel.setText(QCoreApplication.translate("admin_window", u"\u0426\u0435\u043b\u0435\u0432\u043e\u0435 \u043a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u0442\u0440\u0430\u043d\u0437\u0430\u043a\u0446\u0438\u0439 \u0432 \u043c\u0435\u0441\u044f\u0446:", None))
        self.highrisklabel.setText(QCoreApplication.translate("admin_window", u"\u0412\u044b\u0441\u043e\u043a\u0438\u0439 \u0440\u0438\u0441\u043a, \u0435\u0441\u043b\u0438 \u0431\u0430\u043b\u043b >=", None))
        self.mediumrisklabel.setText(QCoreApplication.translate("admin_window", u"\u0421\u0440\u0435\u0434\u043d\u0438\u0439 \u0440\u0438\u0441\u043a, \u0435\u0441\u043b\u0438 \u0431\u0430\u043b\u043b >=", None))
        self.savesettingsbtn.setText(QCoreApplication.translate("admin_window", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u043d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438", None))
        self.setdefbtn.setText(QCoreApplication.translate("admin_window", u"\u0423\u0441\u0442\u0430\u043d\u043e\u0432\u0438\u0442\u044c \u043f\u043e \u0443\u043c\u043e\u043b\u0447\u0430\u043d\u0438\u044e", None))
        self.filters.setTitle(QCoreApplication.translate("admin_window", u"\u0424\u0438\u043b\u044c\u0442\u0440\u044b", None))
        self.risklabel.setText(QCoreApplication.translate("admin_window", u"\u0420\u0438\u0441\u043a:", None))
        self.highcheck.setText(QCoreApplication.translate("admin_window", u"\u0412\u044b\u0441\u043e\u043a\u0438\u0439", None))
        self.mediumcheck.setText(QCoreApplication.translate("admin_window", u"\u0421\u0440\u0435\u0434\u043d\u0438\u0439", None))
        self.lowcheck.setText(QCoreApplication.translate("admin_window", u"\u041d\u0438\u0437\u043a\u0438\u0439", None))
        self.searchlabel.setText(QCoreApplication.translate("admin_window", u"\u041f\u043e\u0438\u0441\u043a:", None))
        self.customersearch.setText("")
        self.customersearch.setPlaceholderText(QCoreApplication.translate("admin_window", u"ID \u043a\u043b\u0438\u0435\u043d\u0442\u0430 \u0438\u043b\u0438 \u0438\u043c\u044f", None))
        self.label_11.setText(QCoreApplication.translate("admin_window", u"\u0421\u0443\u043c\u043c\u0430", None))
        self.label_18.setText(QCoreApplication.translate("admin_window", u"\u043e\u0442", None))
        self.totalfrom.setSpecialValueText(QCoreApplication.translate("admin_window", u"\u043b\u044e\u0431\u0430\u044f", None))
        self.label_19.setText(QCoreApplication.translate("admin_window", u"\u0434\u043e", None))
        self.totalto.setSpecialValueText(QCoreApplication.translate("admin_window", u"\u043b\u044e\u0431\u0430\u044f", None))
        self.lastactivitycheck.setText(QCoreApplication.translate("admin_window", u"\u041f\u043e\u0441\u043b\u0435\u0434\u043d\u044f\u044f \u0430\u043a\u0442\u0438\u0432\u043d\u043e\u0441\u0442\u044c", None))
        self.label_20.setText(QCoreApplication.translate("admin_window", u"c", None))
        self.datefrom.setDisplayFormat(QCoreApplication.translate("admin_window", u"yyyy-MM-dd", None))
        self.label_21.setText(QCoreApplication.translate("admin_window", u"\u043f\u043e", None))
        self.dateto_3.setDisplayFormat(QCoreApplication.translate("admin_window", u"yyyy-MM-dd", None))
        self.applybtn_2.setText(QCoreApplication.translate("admin_window", u"\u041f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c", None))
        self.resetbtn_2.setText(QCoreApplication.translate("admin_window", u"\u0421\u0431\u0440\u043e\u0441\u0438\u0442\u044c", None))
        self.transactionbtn.setText(QCoreApplication.translate("admin_window", u"\u0422\u0440\u0430\u043d\u0437\u0430\u043a\u0446\u0438\u0438", None))
        self.exportbtn.setText(QCoreApplication.translate("admin_window", u"\u042d\u043a\u0441\u043f\u043e\u0440\u0442 \u0432 .xlsx", None))
        self.label_16.setText(QCoreApplication.translate("admin_window", u"\u041a\u043b\u0438\u0435\u043d\u0442\u044b \u043f\u043e \u0433\u0440\u0443\u043f\u043f\u0430\u043c \u0440\u0438\u0441\u043a\u0430:", None))
        self.exportbtn_2.setText(QCoreApplication.translate("admin_window", u"\u042d\u043a\u0441\u043f\u043e\u0440\u0442 \u0432 .xlsx", None))
        self.filters_2.setTitle(QCoreApplication.translate("admin_window", u"\u0424\u0438\u043b\u044c\u0442\u0440\u044b", None))
        self.risklabel_2.setText(QCoreApplication.translate("admin_window", u"\u0420\u0438\u0441\u043a:", None))
        self.highcheck_2.setText(QCoreApplication.translate("admin_window", u"\u0412\u044b\u0441\u043e\u043a\u0438\u0439", None))
        self.mediumcheck_2.setText(QCoreApplication.translate("admin_window", u"\u0421\u0440\u0435\u0434\u043d\u0438\u0439", None))
        self.lowcheck_2.setText(QCoreApplication.translate("admin_window", u"\u041d\u0438\u0437\u043a\u0438\u0439", None))
        self.searchlabel_2.setText(QCoreApplication.translate("admin_window", u"\u041f\u043e\u0438\u0441\u043a:", None))
        self.customersearch_2.setText("")
        self.customersearch_2.setPlaceholderText(QCoreApplication.translate("admin_window", u"ID \u043a\u043b\u0438\u0435\u043d\u0442\u0430 \u0438\u043b\u0438 \u0438\u043c\u044f", None))
        self.label_12.setText(QCoreApplication.translate("admin_window", u"\u0421\u0443\u043c\u043c\u0430", None))
        self.label_22.setText(QCoreApplication.translate("admin_window", u"\u043e\u0442", None))
        self.totalfrom_2.setSpecialValueText(QCoreApplication.translate("admin_window", u"\u043b\u044e\u0431\u0430\u044f", None))
        self.label_23.setText(QCoreApplication.translate("admin_window", u"\u0434\u043e", None))
        self.totalto_2.setSpecialValueText(QCoreApplication.translate("admin_window", u"\u043b\u044e\u0431\u0430\u044f", None))
        self.lastactivitycheck_2.setText(QCoreApplication.translate("admin_window", u"\u041f\u043e\u0441\u043b\u0435\u0434\u043d\u044f\u044f \u0430\u043a\u0442\u0438\u0432\u043d\u043e\u0441\u0442\u044c", None))
        self.label_24.setText(QCoreApplication.translate("admin_window", u"c", None))
        self.datefrom_2.setDisplayFormat(QCoreApplication.translate("admin_window", u"yyyy-MM-dd", None))
        self.label_25.setText(QCoreApplication.translate("admin_window", u"\u043f\u043e", None))
        self.dateto_4.setDisplayFormat(QCoreApplication.translate("admin_window", u"yyyy-MM-dd", None))
        self.applybtn_3.setText(QCoreApplication.translate("admin_window", u"\u041f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c", None))
        self.resetbtn_3.setText(QCoreApplication.translate("admin_window", u"\u0421\u0431\u0440\u043e\u0441\u0438\u0442\u044c", None))
        self.label_17.setText(QCoreApplication.translate("admin_window", u"\u041f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u0438 \u0438 \u043f\u0440\u0430\u0432\u0430 \u0434\u043e\u0441\u0442\u0443\u043f\u0430:", None))
        self.adduserbtn.setText(QCoreApplication.translate("admin_window", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u044f", None))
        self.deleteuserbtn.setText(QCoreApplication.translate("admin_window", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c \u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u044f", None))
        self.dataimportwindow.setText(QCoreApplication.translate("admin_window", u"\u0417\u0430\u0433\u0440\u0443\u0437\u0438\u0442\u044c \u0434\u0430\u043d\u043d\u044b\u0435", None))
        self.scoringwindow.setText(QCoreApplication.translate("admin_window", u"\u0421\u043a\u043e\u0440\u0438\u043d\u0433", None))
        self.customerswindow.setText(QCoreApplication.translate("admin_window", u"\u041a\u043b\u0438\u0435\u043d\u0442\u044b", None))
        self.riskreportswindow.setText(QCoreApplication.translate("admin_window", u"\u041e\u0442\u0447\u0451\u0442", None))
        self.adminwindow.setText(QCoreApplication.translate("admin_window", u"\u0410\u0434\u043c\u0438\u043d", None))
        self.aiwindow.setText(QCoreApplication.translate("admin_window", u"\u0418\u0418-\u0430\u0441\u0441\u0438\u0441\u0442\u0435\u043d\u0442", None))
        self.name.setText(QCoreApplication.translate("admin_window", u"\u0421\u043a\u043e\u0440\u0438\u043d\u0433 \u0438 \u043e\u0446\u0435\u043d\u043a\u0430 \u0440\u0438\u0441\u043a\u043e\u0432", None))
        self.Logo.setText("")
        self.logout_btn.setText("")
    # retranslateUi

