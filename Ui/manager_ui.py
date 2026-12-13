# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'managerwindow.ui'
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
    QTableWidget, QTableWidgetItem, QWidget)
import resources_rc

class Ui_manager_window(object):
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
        self.layoutWidget = QWidget(self.filters)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(10, 20, 1321, 31))
        self.horizontalLayout_8 = QHBoxLayout(self.layoutWidget)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.risklabel = QLabel(self.layoutWidget)
        self.risklabel.setObjectName(u"risklabel")
        self.risklabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"padding-right: 20px")

        self.horizontalLayout_8.addWidget(self.risklabel)

        self.highcheck = QCheckBox(self.layoutWidget)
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

        self.mediumcheck = QCheckBox(self.layoutWidget)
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

        self.lowcheck = QCheckBox(self.layoutWidget)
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

        self.searchlabel = QLabel(self.layoutWidget)
        self.searchlabel.setObjectName(u"searchlabel")
        self.searchlabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_8.addWidget(self.searchlabel)

        self.customersearch = QLineEdit(self.layoutWidget)
        self.customersearch.setObjectName(u"customersearch")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.customersearch.sizePolicy().hasHeightForWidth())
        self.customersearch.setSizePolicy(sizePolicy)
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
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.label_11.sizePolicy().hasHeightForWidth())
        self.label_11.setSizePolicy(sizePolicy1)
        self.label_11.setMinimumSize(QSize(0, 0))
        self.label_11.setMaximumSize(QSize(50, 16777215))
        self.label_11.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"border:none;")

        self.horizontalLayout_12.addWidget(self.label_11)

        self.label_18 = QLabel(self.layoutWidget_4)
        self.label_18.setObjectName(u"label_18")
        sizePolicy1.setHeightForWidth(self.label_18.sizePolicy().hasHeightForWidth())
        self.label_18.setSizePolicy(sizePolicy1)
        self.label_18.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"border:none;")

        self.horizontalLayout_12.addWidget(self.label_18)

        self.totalfrom = QDoubleSpinBox(self.layoutWidget_4)
        self.totalfrom.setObjectName(u"totalfrom")
        sizePolicy1.setHeightForWidth(self.totalfrom.sizePolicy().hasHeightForWidth())
        self.totalfrom.setSizePolicy(sizePolicy1)
        self.totalfrom.setMinimumSize(QSize(100, 0))
        self.totalfrom.setMaximumSize(QSize(150, 16777215))
        self.totalfrom.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")

        self.horizontalLayout_12.addWidget(self.totalfrom)

        self.label_19 = QLabel(self.layoutWidget_4)
        self.label_19.setObjectName(u"label_19")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.label_19.sizePolicy().hasHeightForWidth())
        self.label_19.setSizePolicy(sizePolicy2)
        self.label_19.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"border:none;")

        self.horizontalLayout_12.addWidget(self.label_19)

        self.totalto = QDoubleSpinBox(self.layoutWidget_4)
        self.totalto.setObjectName(u"totalto")
        sizePolicy1.setHeightForWidth(self.totalto.sizePolicy().hasHeightForWidth())
        self.totalto.setSizePolicy(sizePolicy1)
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
        sizePolicy1.setHeightForWidth(self.lastactivitycheck.sizePolicy().hasHeightForWidth())
        self.lastactivitycheck.setSizePolicy(sizePolicy1)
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
        sizePolicy2.setHeightForWidth(self.label_20.sizePolicy().hasHeightForWidth())
        self.label_20.setSizePolicy(sizePolicy2)
        self.label_20.setMinimumSize(QSize(1, 0))
        self.label_20.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"border:none;")

        self.horizontalLayout_12.addWidget(self.label_20)

        self.datefrom = QDateEdit(self.layoutWidget_4)
        self.datefrom.setObjectName(u"datefrom")
        sizePolicy1.setHeightForWidth(self.datefrom.sizePolicy().hasHeightForWidth())
        self.datefrom.setSizePolicy(sizePolicy1)
        self.datefrom.setStyleSheet(u"\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")
        self.datefrom.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.UpDownArrows)

        self.horizontalLayout_12.addWidget(self.datefrom)

        self.label_21 = QLabel(self.layoutWidget_4)
        self.label_21.setObjectName(u"label_21")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.label_21.sizePolicy().hasHeightForWidth())
        self.label_21.setSizePolicy(sizePolicy3)
        self.label_21.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"border:none;")

        self.horizontalLayout_12.addWidget(self.label_21)

        self.dateto_3 = QDateEdit(self.layoutWidget_4)
        self.dateto_3.setObjectName(u"dateto_3")
        sizePolicy1.setHeightForWidth(self.dateto_3.sizePolicy().hasHeightForWidth())
        self.dateto_3.setSizePolicy(sizePolicy1)
        self.dateto_3.setStyleSheet(u"\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")
        self.dateto_3.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.UpDownArrows)

        self.horizontalLayout_12.addWidget(self.dateto_3)

        self.applybtn_2 = QPushButton(self.layoutWidget_4)
        self.applybtn_2.setObjectName(u"applybtn_2")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.applybtn_2.sizePolicy().hasHeightForWidth())
        self.applybtn_2.setSizePolicy(sizePolicy4)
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
        sizePolicy4.setHeightForWidth(self.resetbtn_2.sizePolicy().hasHeightForWidth())
        self.resetbtn_2.setSizePolicy(sizePolicy4)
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
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.transactionbtn.sizePolicy().hasHeightForWidth())
        self.transactionbtn.setSizePolicy(sizePolicy5)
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
        sizePolicy5.setHeightForWidth(self.exportbtn.sizePolicy().hasHeightForWidth())
        self.exportbtn.setSizePolicy(sizePolicy5)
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
        self.label_16.setGeometry(QRect(20, 10, 211, 26))
        self.label_16.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")
        self.fullotchetable = QTableWidget(self.riskreportspage)
        self.fullotchetable.setObjectName(u"fullotchetable")
        self.fullotchetable.setGeometry(QRect(20, 40, 1341, 731))
        self.fullotchetable.setStyleSheet(u"QTableWidget {\n"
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
        sizePolicy5.setHeightForWidth(self.exportbtn_2.sizePolicy().hasHeightForWidth())
        self.exportbtn_2.setSizePolicy(sizePolicy5)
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
        self.stackedWidget.addWidget(self.riskreportspage)
        self.customerswindow = QPushButton(self.centralwidget)
        self.buttonGroup = QButtonGroup(admin_window)
        self.buttonGroup.setObjectName(u"buttonGroup")
        self.buttonGroup.addButton(self.customerswindow)
        self.customerswindow.setObjectName(u"customerswindow")
        self.customerswindow.setGeometry(QRect(20, 100, 191, 51))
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
        icon = QIcon()
        icon.addFile(u":/res/clients.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.customerswindow.setIcon(icon)
        self.customerswindow.setCheckable(True)
        self.riskreportswindow = QPushButton(self.centralwidget)
        self.buttonGroup.addButton(self.riskreportswindow)
        self.riskreportswindow.setObjectName(u"riskreportswindow")
        self.riskreportswindow.setGeometry(QRect(20, 170, 191, 51))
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
        icon1 = QIcon()
        icon1.addFile(u":/res/otchet.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.riskreportswindow.setIcon(icon1)
        self.riskreportswindow.setCheckable(True)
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
        icon2 = QIcon()
        icon2.addFile(u":/res/ai.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.aiwindow.setIcon(icon2)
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
        icon3 = QIcon()
        icon3.addFile(u":/res/logout.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.logout_btn.setIcon(icon3)
        self.logout_btn.setCheckable(False)
        admin_window.setCentralWidget(self.centralwidget)
        self.riskreportswindow.raise_()
        self.customerswindow.raise_()
        self.aiwindow.raise_()
        self.stackedWidget.raise_()
        self.frame.raise_()

        self.retranslateUi(admin_window)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(admin_window)
    # setupUi

    def retranslateUi(self, admin_window):
        admin_window.setWindowTitle(QCoreApplication.translate("admin_window", u"MainWindow", None))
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
        self.customerswindow.setText(QCoreApplication.translate("admin_window", u"\u041a\u043b\u0438\u0435\u043d\u0442\u044b", None))
        self.riskreportswindow.setText(QCoreApplication.translate("admin_window", u"\u041e\u0442\u0447\u0451\u0442", None))
        self.aiwindow.setText(QCoreApplication.translate("admin_window", u"\u0418\u0418-\u0430\u0441\u0441\u0438\u0441\u0442\u0435\u043d\u0442", None))
        self.name.setText(QCoreApplication.translate("admin_window", u"\u0421\u043a\u043e\u0440\u0438\u043d\u0433 \u0438 \u043e\u0446\u0435\u043d\u043a\u0430 \u0440\u0438\u0441\u043a\u043e\u0432", None))
        self.Logo.setText("")
        self.logout_btn.setText("")
    # retranslateUi

