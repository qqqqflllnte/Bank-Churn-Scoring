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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QDateEdit,
    QDoubleSpinBox, QFrame, QGroupBox, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QStackedWidget, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_admin_window(object):
    def setupUi(self, admin_window):
        if not admin_window.objectName():
            admin_window.setObjectName(u"admin_window")
        admin_window.resize(1600, 900)
        admin_window.setMinimumSize(QSize(1600, 900))
        admin_window.setMaximumSize(QSize(1600, 900))
        admin_window.setStyleSheet(u"background-color: rgb(229, 251, 255);")
        self.centralwidget = QWidget(admin_window)
        self.centralwidget.setObjectName(u"centralwidget")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setGeometry(QRect(0, 70, 1601, 821))
        self.stackedWidget.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.stackedWidget.setFrameShape(QFrame.Shape.NoFrame)
        self.stackedWidget.setFrameShadow(QFrame.Shadow.Raised)
        self.customerspage = QWidget()
        self.customerspage.setObjectName(u"customerspage")
        self.filters = QGroupBox(self.customerspage)
        self.filters.setObjectName(u"filters")
        self.filters.setGeometry(QRect(20, 10, 1561, 91))
        self.filters.setStyleSheet(u"QGroupBox {\n"
"    border: 2px solid #3498db;\n"
"    border-radius: 6px;\n"
"    margin-top: 10px;\n"
"	color:black;\n"
"	font: 11pt \"Roboto medium\";\n"
"}\n"
"\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    subcontrol-position: top left;\n"
"    left: 10px;\n"
"    padding: 0 5px;\n"
"}")
        self.layoutWidget = QWidget(self.filters)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(10, 20, 1541, 30))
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
"    color: black;\n"
"    spacing: 8px;   \n"
"	font: 10pt \"Roboto light\";\n"
"	padding-right:15px;\n"
"}\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 2px solid rgb(169, 208, 255);\n"
"    border-radius: 4px;\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    background-color: rgb(169, 208, 255);\n"
"    border-color: rgb(169, 208, 255);\n"
"    background-color: qradialgradient(cx:0.5, cy:0.5, radius:0.4, fx:0.5, fy:0.5, stop:0 rgb(255, 255, 255), stop:0.6 rgb(255, 255, 255), stop:0.7 rgb(169, 208, 255), stop:1 rgb(169, 208, 255));\n"
"}\n"
"")
        self.highcheck.setChecked(True)
        self.highcheck.setTristate(False)

        self.horizontalLayout_8.addWidget(self.highcheck)

        self.mediumcheck = QCheckBox(self.layoutWidget)
        self.mediumcheck.setObjectName(u"mediumcheck")
        self.mediumcheck.setStyleSheet(u"QCheckBox {\n"
"    color: black;\n"
"    spacing: 8px;   \n"
"	font: 10pt \"Roboto light\";\n"
"	padding-right:15px;\n"
"}\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 2px solid rgb(169, 208, 255);\n"
"    border-radius: 4px;\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    background-color: rgb(169, 208, 255);\n"
"    border-color: rgb(169, 208, 255);\n"
"    background-color: qradialgradient(cx:0.5, cy:0.5, radius:0.4, fx:0.5, fy:0.5, stop:0 rgb(255, 255, 255), stop:0.6 rgb(255, 255, 255), stop:0.7 rgb(169, 208, 255), stop:1 rgb(169, 208, 255));\n"
"}\n"
"")
        self.mediumcheck.setChecked(True)

        self.horizontalLayout_8.addWidget(self.mediumcheck)

        self.lowcheck = QCheckBox(self.layoutWidget)
        self.lowcheck.setObjectName(u"lowcheck")
        self.lowcheck.setStyleSheet(u"QCheckBox {\n"
"    color: black;\n"
"    spacing: 8px;   \n"
"	font: 10pt \"Roboto light\";\n"
"	padding-right: 33px;\n"
"}\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 2px solid rgb(169, 208, 255);\n"
"    border-radius: 4px;\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    background-color: rgb(169, 208, 255);\n"
"    border-color: rgb(169, 208, 255);\n"
"    background-color: qradialgradient(cx:0.5, cy:0.5, radius:0.4, fx:0.5, fy:0.5, stop:0 rgb(255, 255, 255), stop:0.6 rgb(255, 255, 255), stop:0.7 rgb(169, 208, 255), stop:1 rgb(169, 208, 255));\n"
"}\n"
"")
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
        self.customersearch.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_8.addWidget(self.customersearch)

        self.layoutWidget_4 = QWidget(self.filters)
        self.layoutWidget_4.setObjectName(u"layoutWidget_4")
        self.layoutWidget_4.setGeometry(QRect(10, 50, 1541, 31))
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
"color: black;")

        self.horizontalLayout_12.addWidget(self.label_11)

        self.label_18 = QLabel(self.layoutWidget_4)
        self.label_18.setObjectName(u"label_18")
        sizePolicy1.setHeightForWidth(self.label_18.sizePolicy().hasHeightForWidth())
        self.label_18.setSizePolicy(sizePolicy1)
        self.label_18.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_12.addWidget(self.label_18)

        self.totalfrom = QDoubleSpinBox(self.layoutWidget_4)
        self.totalfrom.setObjectName(u"totalfrom")
        sizePolicy1.setHeightForWidth(self.totalfrom.sizePolicy().hasHeightForWidth())
        self.totalfrom.setSizePolicy(sizePolicy1)
        self.totalfrom.setMinimumSize(QSize(100, 0))
        self.totalfrom.setMaximumSize(QSize(150, 16777215))
        self.totalfrom.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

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
"color: black;")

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
"color: black;")

        self.horizontalLayout_12.addWidget(self.totalto)

        self.lastactivitycheck = QCheckBox(self.layoutWidget_4)
        self.lastactivitycheck.setObjectName(u"lastactivitycheck")
        sizePolicy1.setHeightForWidth(self.lastactivitycheck.sizePolicy().hasHeightForWidth())
        self.lastactivitycheck.setSizePolicy(sizePolicy1)
        self.lastactivitycheck.setStyleSheet(u"QCheckBox {\n"
"    color: black;\n"
"    spacing: 8px;   \n"
"	font: 11pt \"Roboto light\";\n"
"	padding-right:15px;\n"
"}\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 2px solid rgb(169, 208, 255);\n"
"    border-radius: 4px;\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    background-color: rgb(169, 208, 255);\n"
"    border-color: rgb(169, 208, 255);\n"
"    background-color: qradialgradient(cx:0.5, cy:0.5, radius:0.4, fx:0.5, fy:0.5, stop:0 rgb(255, 255, 255), stop:0.6 rgb(255, 255, 255), stop:0.7 rgb(169, 208, 255), stop:1 rgb(169, 208, 255));\n"
"}\n"
"")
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
"color: black;")

        self.horizontalLayout_12.addWidget(self.label_20)

        self.datefrom = QDateEdit(self.layoutWidget_4)
        self.datefrom.setObjectName(u"datefrom")
        sizePolicy1.setHeightForWidth(self.datefrom.sizePolicy().hasHeightForWidth())
        self.datefrom.setSizePolicy(sizePolicy1)
        self.datefrom.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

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
"color: black;")

        self.horizontalLayout_12.addWidget(self.label_21)

        self.dateto_3 = QDateEdit(self.layoutWidget_4)
        self.dateto_3.setObjectName(u"dateto_3")
        sizePolicy1.setHeightForWidth(self.dateto_3.sizePolicy().hasHeightForWidth())
        self.dateto_3.setSizePolicy(sizePolicy1)
        self.dateto_3.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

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
"background-color: rgb(169, 208, 255);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(0,0,0);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(149, 188, 235);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(129, 168, 215);\n"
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
"background-color: rgb(169, 208, 255);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(0,0,0);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(149, 188, 235);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(129, 168, 215);\n"
"}\n"
"\n"
"")

        self.horizontalLayout_12.addWidget(self.resetbtn_2)

        self.customerstable = QTableWidget(self.customerspage)
        self.customerstable.setObjectName(u"customerstable")
        self.customerstable.setGeometry(QRect(20, 110, 1561, 671))
        self.customerstable.setStyleSheet(u"border: 1px solid rgb(169, 208, 255);;\n"
"border-radius:12px;")
        self.transactionbtn = QPushButton(self.customerspage)
        self.transactionbtn.setObjectName(u"transactionbtn")
        self.transactionbtn.setGeometry(QRect(1370, 790, 101, 31))
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.transactionbtn.sizePolicy().hasHeightForWidth())
        self.transactionbtn.setSizePolicy(sizePolicy5)
        self.transactionbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.transactionbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(169, 208, 255);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(0,0,0);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(149, 188, 235);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(129, 168, 215);\n"
"}\n"
"\n"
"")
        self.exportbtn = QPushButton(self.customerspage)
        self.exportbtn.setObjectName(u"exportbtn")
        self.exportbtn.setGeometry(QRect(1480, 790, 101, 31))
        sizePolicy5.setHeightForWidth(self.exportbtn.sizePolicy().hasHeightForWidth())
        self.exportbtn.setSizePolicy(sizePolicy5)
        self.exportbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.exportbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(169, 208, 255);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(0,0,0);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(149, 188, 235);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(129, 168, 215);\n"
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
        self.customerstable_2.setGeometry(QRect(20, 130, 1561, 651))
        self.customerstable_2.setStyleSheet(u"border: 1px solid rgb(169, 208, 255);;\n"
"border-radius:12px;")
        self.exportbtn_2 = QPushButton(self.riskreportspage)
        self.exportbtn_2.setObjectName(u"exportbtn_2")
        self.exportbtn_2.setGeometry(QRect(1480, 790, 101, 31))
        sizePolicy5.setHeightForWidth(self.exportbtn_2.sizePolicy().hasHeightForWidth())
        self.exportbtn_2.setSizePolicy(sizePolicy5)
        self.exportbtn_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.exportbtn_2.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(169, 208, 255);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(0,0,0);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(149, 188, 235);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(129, 168, 215);\n"
"}\n"
"\n"
"")
        self.filters_2 = QGroupBox(self.riskreportspage)
        self.filters_2.setObjectName(u"filters_2")
        self.filters_2.setGeometry(QRect(20, 10, 1561, 91))
        self.filters_2.setStyleSheet(u"QGroupBox {\n"
"    border: 2px solid #3498db;\n"
"    border-radius: 6px;\n"
"    margin-top: 10px;\n"
"	color:black;\n"
"	font: 11pt \"Roboto medium\";\n"
"}\n"
"\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    subcontrol-position: top left;\n"
"    left: 10px;\n"
"    padding: 0 5px;\n"
"}")
        self.layoutWidget_2 = QWidget(self.filters_2)
        self.layoutWidget_2.setObjectName(u"layoutWidget_2")
        self.layoutWidget_2.setGeometry(QRect(10, 20, 1541, 30))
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
"    color: black;\n"
"    spacing: 8px;   \n"
"	font: 10pt \"Roboto light\";\n"
"	padding-right:15px;\n"
"}\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 2px solid rgb(169, 208, 255);\n"
"    border-radius: 4px;\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    background-color: rgb(169, 208, 255);\n"
"    border-color: rgb(169, 208, 255);\n"
"    background-color: qradialgradient(cx:0.5, cy:0.5, radius:0.4, fx:0.5, fy:0.5, stop:0 rgb(255, 255, 255), stop:0.6 rgb(255, 255, 255), stop:0.7 rgb(169, 208, 255), stop:1 rgb(169, 208, 255));\n"
"}\n"
"")
        self.highcheck_2.setChecked(True)
        self.highcheck_2.setTristate(False)

        self.horizontalLayout_9.addWidget(self.highcheck_2)

        self.mediumcheck_2 = QCheckBox(self.layoutWidget_2)
        self.mediumcheck_2.setObjectName(u"mediumcheck_2")
        self.mediumcheck_2.setStyleSheet(u"QCheckBox {\n"
"    color: black;\n"
"    spacing: 8px;   \n"
"	font: 10pt \"Roboto light\";\n"
"	padding-right:15px;\n"
"}\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 2px solid rgb(169, 208, 255);\n"
"    border-radius: 4px;\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    background-color: rgb(169, 208, 255);\n"
"    border-color: rgb(169, 208, 255);\n"
"    background-color: qradialgradient(cx:0.5, cy:0.5, radius:0.4, fx:0.5, fy:0.5, stop:0 rgb(255, 255, 255), stop:0.6 rgb(255, 255, 255), stop:0.7 rgb(169, 208, 255), stop:1 rgb(169, 208, 255));\n"
"}\n"
"")
        self.mediumcheck_2.setChecked(True)

        self.horizontalLayout_9.addWidget(self.mediumcheck_2)

        self.lowcheck_2 = QCheckBox(self.layoutWidget_2)
        self.lowcheck_2.setObjectName(u"lowcheck_2")
        self.lowcheck_2.setStyleSheet(u"QCheckBox {\n"
"    color: black;\n"
"    spacing: 8px;   \n"
"	font: 10pt \"Roboto light\";\n"
"	padding-right: 33px;\n"
"}\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 2px solid rgb(169, 208, 255);\n"
"    border-radius: 4px;\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    background-color: rgb(169, 208, 255);\n"
"    border-color: rgb(169, 208, 255);\n"
"    background-color: qradialgradient(cx:0.5, cy:0.5, radius:0.4, fx:0.5, fy:0.5, stop:0 rgb(255, 255, 255), stop:0.6 rgb(255, 255, 255), stop:0.7 rgb(169, 208, 255), stop:1 rgb(169, 208, 255));\n"
"}\n"
"")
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
        sizePolicy.setHeightForWidth(self.customersearch_2.sizePolicy().hasHeightForWidth())
        self.customersearch_2.setSizePolicy(sizePolicy)
        self.customersearch_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_9.addWidget(self.customersearch_2)

        self.layoutWidget_5 = QWidget(self.filters_2)
        self.layoutWidget_5.setObjectName(u"layoutWidget_5")
        self.layoutWidget_5.setGeometry(QRect(10, 50, 1541, 31))
        self.horizontalLayout_13 = QHBoxLayout(self.layoutWidget_5)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.label_12 = QLabel(self.layoutWidget_5)
        self.label_12.setObjectName(u"label_12")
        sizePolicy1.setHeightForWidth(self.label_12.sizePolicy().hasHeightForWidth())
        self.label_12.setSizePolicy(sizePolicy1)
        self.label_12.setMinimumSize(QSize(0, 0))
        self.label_12.setMaximumSize(QSize(50, 16777215))
        self.label_12.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.label_12)

        self.label_22 = QLabel(self.layoutWidget_5)
        self.label_22.setObjectName(u"label_22")
        sizePolicy1.setHeightForWidth(self.label_22.sizePolicy().hasHeightForWidth())
        self.label_22.setSizePolicy(sizePolicy1)
        self.label_22.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.label_22)

        self.totalfrom_2 = QDoubleSpinBox(self.layoutWidget_5)
        self.totalfrom_2.setObjectName(u"totalfrom_2")
        sizePolicy1.setHeightForWidth(self.totalfrom_2.sizePolicy().hasHeightForWidth())
        self.totalfrom_2.setSizePolicy(sizePolicy1)
        self.totalfrom_2.setMinimumSize(QSize(100, 0))
        self.totalfrom_2.setMaximumSize(QSize(150, 16777215))
        self.totalfrom_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.totalfrom_2)

        self.label_23 = QLabel(self.layoutWidget_5)
        self.label_23.setObjectName(u"label_23")
        sizePolicy2.setHeightForWidth(self.label_23.sizePolicy().hasHeightForWidth())
        self.label_23.setSizePolicy(sizePolicy2)
        self.label_23.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.label_23)

        self.totalto_2 = QDoubleSpinBox(self.layoutWidget_5)
        self.totalto_2.setObjectName(u"totalto_2")
        sizePolicy1.setHeightForWidth(self.totalto_2.sizePolicy().hasHeightForWidth())
        self.totalto_2.setSizePolicy(sizePolicy1)
        self.totalto_2.setMinimumSize(QSize(100, 0))
        self.totalto_2.setMaximumSize(QSize(150, 16777215))
        self.totalto_2.setBaseSize(QSize(0, 0))
        self.totalto_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.totalto_2)

        self.lastactivitycheck_2 = QCheckBox(self.layoutWidget_5)
        self.lastactivitycheck_2.setObjectName(u"lastactivitycheck_2")
        sizePolicy1.setHeightForWidth(self.lastactivitycheck_2.sizePolicy().hasHeightForWidth())
        self.lastactivitycheck_2.setSizePolicy(sizePolicy1)
        self.lastactivitycheck_2.setStyleSheet(u"QCheckBox {\n"
"    color: black;\n"
"    spacing: 8px;   \n"
"	font: 11pt \"Roboto light\";\n"
"	padding-right:15px;\n"
"}\n"
"QCheckBox::indicator {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border: 2px solid rgb(169, 208, 255);\n"
"    border-radius: 4px;\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    background-color: rgb(169, 208, 255);\n"
"    border-color: rgb(169, 208, 255);\n"
"    background-color: qradialgradient(cx:0.5, cy:0.5, radius:0.4, fx:0.5, fy:0.5, stop:0 rgb(255, 255, 255), stop:0.6 rgb(255, 255, 255), stop:0.7 rgb(169, 208, 255), stop:1 rgb(169, 208, 255));\n"
"}\n"
"")
        self.lastactivitycheck_2.setChecked(True)
        self.lastactivitycheck_2.setTristate(False)

        self.horizontalLayout_13.addWidget(self.lastactivitycheck_2)

        self.label_24 = QLabel(self.layoutWidget_5)
        self.label_24.setObjectName(u"label_24")
        sizePolicy2.setHeightForWidth(self.label_24.sizePolicy().hasHeightForWidth())
        self.label_24.setSizePolicy(sizePolicy2)
        self.label_24.setMinimumSize(QSize(1, 0))
        self.label_24.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.label_24)

        self.datefrom_2 = QDateEdit(self.layoutWidget_5)
        self.datefrom_2.setObjectName(u"datefrom_2")
        sizePolicy1.setHeightForWidth(self.datefrom_2.sizePolicy().hasHeightForWidth())
        self.datefrom_2.setSizePolicy(sizePolicy1)
        self.datefrom_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.datefrom_2)

        self.label_25 = QLabel(self.layoutWidget_5)
        self.label_25.setObjectName(u"label_25")
        sizePolicy3.setHeightForWidth(self.label_25.sizePolicy().hasHeightForWidth())
        self.label_25.setSizePolicy(sizePolicy3)
        self.label_25.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.label_25)

        self.dateto_4 = QDateEdit(self.layoutWidget_5)
        self.dateto_4.setObjectName(u"dateto_4")
        sizePolicy1.setHeightForWidth(self.dateto_4.sizePolicy().hasHeightForWidth())
        self.dateto_4.setSizePolicy(sizePolicy1)
        self.dateto_4.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_13.addWidget(self.dateto_4)

        self.applybtn_3 = QPushButton(self.layoutWidget_5)
        self.applybtn_3.setObjectName(u"applybtn_3")
        sizePolicy4.setHeightForWidth(self.applybtn_3.sizePolicy().hasHeightForWidth())
        self.applybtn_3.setSizePolicy(sizePolicy4)
        self.applybtn_3.setMinimumSize(QSize(100, 0))
        self.applybtn_3.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.applybtn_3.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(169, 208, 255);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(0,0,0);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(149, 188, 235);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(129, 168, 215);\n"
"}\n"
"\n"
"")

        self.horizontalLayout_13.addWidget(self.applybtn_3)

        self.resetbtn_3 = QPushButton(self.layoutWidget_5)
        self.resetbtn_3.setObjectName(u"resetbtn_3")
        sizePolicy4.setHeightForWidth(self.resetbtn_3.sizePolicy().hasHeightForWidth())
        self.resetbtn_3.setSizePolicy(sizePolicy4)
        self.resetbtn_3.setMinimumSize(QSize(100, 0))
        self.resetbtn_3.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.resetbtn_3.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(169, 208, 255);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(0,0,0);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(149, 188, 235);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(129, 168, 215);\n"
"}\n"
"\n"
"")

        self.horizontalLayout_13.addWidget(self.resetbtn_3)

        self.stackedWidget.addWidget(self.riskreportspage)
        self.customerswindow = QPushButton(self.centralwidget)
        self.buttonGroup = QButtonGroup(admin_window)
        self.buttonGroup.setObjectName(u"buttonGroup")
        self.buttonGroup.addButton(self.customerswindow)
        self.customerswindow.setObjectName(u"customerswindow")
        self.customerswindow.setGeometry(QRect(20, 30, 101, 51))
        self.customerswindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.customerswindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(149, 188, 235);\n"
"border-radius: 5px;\n"
"padding-bottom: 10px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(0,0,0);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(129, 168, 215);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(129, 168, 215);\n"
"}\n"
"\n"
"\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(169, 208, 255);\n"
"color: rgb(0, 0, 0);\n"
"}")
        self.customerswindow.setCheckable(True)
        self.riskreportswindow = QPushButton(self.centralwidget)
        self.buttonGroup.addButton(self.riskreportswindow)
        self.riskreportswindow.setObjectName(u"riskreportswindow")
        self.riskreportswindow.setGeometry(QRect(130, 30, 101, 51))
        self.riskreportswindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.riskreportswindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(149, 188, 235);\n"
"border-radius: 5px;\n"
"padding-bottom: 10px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(0,0,0);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(129, 168, 215);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(129, 168, 215);\n"
"}\n"
"\n"
"\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(169, 208, 255);\n"
"color: rgb(0, 0, 0);\n"
"}")
        self.riskreportswindow.setCheckable(True)
        self.aiwindow = QPushButton(self.centralwidget)
        self.aiwindow.setObjectName(u"aiwindow")
        self.aiwindow.setGeometry(QRect(1460, 30, 131, 51))
        self.aiwindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.aiwindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(149, 188, 235);\n"
"border-radius: 5px;\n"
"padding-bottom: 10px;\n"
"font: 10pt \"Roboto\";\n"
"color: rgb(0,0,0);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(129, 168, 215);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(129, 168, 215);\n"
"}\n"
"\n"
"\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(169, 208, 255);\n"
"color: rgb(0, 0, 0);\n"
"}")
        self.aiwindow.setCheckable(False)
        admin_window.setCentralWidget(self.centralwidget)
        self.riskreportswindow.raise_()
        self.customerswindow.raise_()
        self.aiwindow.raise_()
        self.stackedWidget.raise_()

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
        self.customerswindow.setText(QCoreApplication.translate("admin_window", u"\u041a\u043b\u0438\u0435\u043d\u0442\u044b", None))
        self.riskreportswindow.setText(QCoreApplication.translate("admin_window", u"\u041e\u0442\u0447\u0451\u0442", None))
        self.aiwindow.setText(QCoreApplication.translate("admin_window", u"\u0418\u0418-\u0430\u0441\u0441\u0438\u0441\u0442\u0435\u043d\u0442", None))
    # retranslateUi

