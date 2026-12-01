# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'managerwindow.ui'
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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QDateEdit,
    QDoubleSpinBox, QFrame, QGroupBox, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QStackedWidget, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_manager_window(object):
    def setupUi(self, manager_window):
        if not manager_window.objectName():
            manager_window.setObjectName(u"manager_window")
        manager_window.resize(1020, 600)
        manager_window.setMinimumSize(QSize(1020, 600))
        manager_window.setMaximumSize(QSize(1020, 600))
        manager_window.setStyleSheet(u"background-color: rgb(40, 40, 40);")
        self.centralwidget = QWidget(manager_window)
        self.centralwidget.setObjectName(u"centralwidget")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setGeometry(QRect(0, 70, 1021, 601))
        self.stackedWidget.setStyleSheet(u"background-color: rgb(50, 50, 50);\n"
"")
        self.stackedWidget.setFrameShape(QFrame.Shape.NoFrame)
        self.stackedWidget.setFrameShadow(QFrame.Shadow.Raised)
        self.customerspage = QWidget()
        self.customerspage.setObjectName(u"customerspage")
        self.filters = QGroupBox(self.customerspage)
        self.filters.setObjectName(u"filters")
        self.filters.setGeometry(QRect(20, 10, 981, 91))
        self.filters.setStyleSheet(u"background-color:none;")
        self.layoutWidget_6 = QWidget(self.filters)
        self.layoutWidget_6.setObjectName(u"layoutWidget_6")
        self.layoutWidget_6.setGeometry(QRect(10, 20, 961, 26))
        self.horizontalLayout_8 = QHBoxLayout(self.layoutWidget_6)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.risklabel = QLabel(self.layoutWidget_6)
        self.risklabel.setObjectName(u"risklabel")
        self.risklabel.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 5px")

        self.horizontalLayout_8.addWidget(self.risklabel)

        self.highcheck = QCheckBox(self.layoutWidget_6)
        self.highcheck.setObjectName(u"highcheck")
        self.highcheck.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 10px;\n"
"padding-left: 10px;\n"
"")
        self.highcheck.setChecked(True)
        self.highcheck.setTristate(False)

        self.horizontalLayout_8.addWidget(self.highcheck)

        self.mediumcheck = QCheckBox(self.layoutWidget_6)
        self.mediumcheck.setObjectName(u"mediumcheck")
        self.mediumcheck.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 10px")
        self.mediumcheck.setChecked(True)

        self.horizontalLayout_8.addWidget(self.mediumcheck)

        self.lowcheck = QCheckBox(self.layoutWidget_6)
        self.lowcheck.setObjectName(u"lowcheck")
        self.lowcheck.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 25px")
        self.lowcheck.setChecked(True)

        self.horizontalLayout_8.addWidget(self.lowcheck)

        self.searchlabel = QLabel(self.layoutWidget_6)
        self.searchlabel.setObjectName(u"searchlabel")
        self.searchlabel.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";")

        self.horizontalLayout_8.addWidget(self.searchlabel)

        self.customersearch = QLineEdit(self.layoutWidget_6)
        self.customersearch.setObjectName(u"customersearch")
        self.customersearch.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";")

        self.horizontalLayout_8.addWidget(self.customersearch)

        self.layoutWidget_7 = QWidget(self.filters)
        self.layoutWidget_7.setObjectName(u"layoutWidget_7")
        self.layoutWidget_7.setGeometry(QRect(10, 50, 961, 28))
        self.horizontalLayout_12 = QHBoxLayout(self.layoutWidget_7)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.label_11 = QLabel(self.layoutWidget_7)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 5px")

        self.horizontalLayout_12.addWidget(self.label_11)

        self.label_18 = QLabel(self.layoutWidget_7)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"paddint-left: 5px")

        self.horizontalLayout_12.addWidget(self.label_18)

        self.totalfrom = QDoubleSpinBox(self.layoutWidget_7)
        self.totalfrom.setObjectName(u"totalfrom")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.totalfrom.sizePolicy().hasHeightForWidth())
        self.totalfrom.setSizePolicy(sizePolicy)
        self.totalfrom.setMaximumSize(QSize(100, 16777215))

        self.horizontalLayout_12.addWidget(self.totalfrom)

        self.label_19 = QLabel(self.layoutWidget_7)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-left: 5px")

        self.horizontalLayout_12.addWidget(self.label_19)

        self.totalto = QDoubleSpinBox(self.layoutWidget_7)
        self.totalto.setObjectName(u"totalto")
        sizePolicy.setHeightForWidth(self.totalto.sizePolicy().hasHeightForWidth())
        self.totalto.setSizePolicy(sizePolicy)
        self.totalto.setMinimumSize(QSize(15, 0))
        self.totalto.setMaximumSize(QSize(100, 16777215))
        self.totalto.setBaseSize(QSize(0, 0))

        self.horizontalLayout_12.addWidget(self.totalto)

        self.lastactivitycheck = QCheckBox(self.layoutWidget_7)
        self.lastactivitycheck.setObjectName(u"lastactivitycheck")
        self.lastactivitycheck.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 5px;\n"
"padding-left: 10px;\n"
"")
        self.lastactivitycheck.setChecked(True)
        self.lastactivitycheck.setTristate(False)

        self.horizontalLayout_12.addWidget(self.lastactivitycheck)

        self.label_20 = QLabel(self.layoutWidget_7)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-left:5px;\n"
"padding-right:0px")

        self.horizontalLayout_12.addWidget(self.label_20)

        self.datefrom = QDateEdit(self.layoutWidget_7)
        self.datefrom.setObjectName(u"datefrom")

        self.horizontalLayout_12.addWidget(self.datefrom)

        self.label_21 = QLabel(self.layoutWidget_7)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-left: 4px")

        self.horizontalLayout_12.addWidget(self.label_21)

        self.dateto_3 = QDateEdit(self.layoutWidget_7)
        self.dateto_3.setObjectName(u"dateto_3")

        self.horizontalLayout_12.addWidget(self.dateto_3)

        self.applybtn_2 = QPushButton(self.layoutWidget_7)
        self.applybtn_2.setObjectName(u"applybtn_2")
        sizePolicy.setHeightForWidth(self.applybtn_2.sizePolicy().hasHeightForWidth())
        self.applybtn_2.setSizePolicy(sizePolicy)
        self.applybtn_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.applybtn_2.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(59, 59, 59);\n"
"border-radius: 5px;\n"
"font: 9pt \"Microsoft YaHei UI\";\n"
"border: 1px solid rgb(65,65,65)\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"color: rgb(255,255,255)\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(69, 69, 69);\n"
"}")

        self.horizontalLayout_12.addWidget(self.applybtn_2)

        self.resetbtn_2 = QPushButton(self.layoutWidget_7)
        self.resetbtn_2.setObjectName(u"resetbtn_2")
        sizePolicy.setHeightForWidth(self.resetbtn_2.sizePolicy().hasHeightForWidth())
        self.resetbtn_2.setSizePolicy(sizePolicy)
        self.resetbtn_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.resetbtn_2.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(59, 59, 59);\n"
"border-radius: 5px;\n"
"font: 9pt \"Microsoft YaHei UI\";\n"
"border: 1px solid rgb(65,65,65)\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"color: rgb(255,255,255)\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(69, 69, 69);\n"
"}")

        self.horizontalLayout_12.addWidget(self.resetbtn_2)

        self.customerstable = QTableWidget(self.customerspage)
        self.customerstable.setObjectName(u"customerstable")
        self.customerstable.setGeometry(QRect(20, 110, 981, 381))
        self.transactionbtn = QPushButton(self.customerspage)
        self.transactionbtn.setObjectName(u"transactionbtn")
        self.transactionbtn.setGeometry(QRect(800, 500, 91, 21))
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.transactionbtn.sizePolicy().hasHeightForWidth())
        self.transactionbtn.setSizePolicy(sizePolicy1)
        self.transactionbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.transactionbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(59, 59, 59);\n"
"border-radius: 5px;\n"
"font: 9pt \"Microsoft YaHei UI\";\n"
"border: 1px solid rgb(65,65,65)\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"color: rgb(255,255,255)\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(69, 69, 69);\n"
"}")
        self.exportbtn = QPushButton(self.customerspage)
        self.exportbtn.setObjectName(u"exportbtn")
        self.exportbtn.setGeometry(QRect(900, 500, 101, 21))
        sizePolicy1.setHeightForWidth(self.exportbtn.sizePolicy().hasHeightForWidth())
        self.exportbtn.setSizePolicy(sizePolicy1)
        self.exportbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.exportbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(59, 59, 59);\n"
"border-radius: 5px;\n"
"font: 9pt \"Microsoft YaHei UI\";\n"
"border: 1px solid rgb(65,65,65)\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"color: rgb(255,255,255)\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(69, 69, 69);\n"
"}")
        self.stackedWidget.addWidget(self.customerspage)
        self.riskreportspage = QWidget()
        self.riskreportspage.setObjectName(u"riskreportspage")
        self.filters_2 = QGroupBox(self.riskreportspage)
        self.filters_2.setObjectName(u"filters_2")
        self.filters_2.setGeometry(QRect(20, 10, 981, 91))
        self.filters_2.setStyleSheet(u"background-color:none;")
        self.layoutWidget_8 = QWidget(self.filters_2)
        self.layoutWidget_8.setObjectName(u"layoutWidget_8")
        self.layoutWidget_8.setGeometry(QRect(10, 20, 961, 26))
        self.horizontalLayout_10 = QHBoxLayout(self.layoutWidget_8)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.risklabel_2 = QLabel(self.layoutWidget_8)
        self.risklabel_2.setObjectName(u"risklabel_2")
        self.risklabel_2.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 5px")

        self.horizontalLayout_10.addWidget(self.risklabel_2)

        self.highcheck_2 = QCheckBox(self.layoutWidget_8)
        self.highcheck_2.setObjectName(u"highcheck_2")
        self.highcheck_2.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 10px;\n"
"padding-left: 10px;\n"
"")
        self.highcheck_2.setChecked(True)
        self.highcheck_2.setTristate(False)

        self.horizontalLayout_10.addWidget(self.highcheck_2)

        self.mediumcheck_2 = QCheckBox(self.layoutWidget_8)
        self.mediumcheck_2.setObjectName(u"mediumcheck_2")
        self.mediumcheck_2.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 10px")
        self.mediumcheck_2.setChecked(True)

        self.horizontalLayout_10.addWidget(self.mediumcheck_2)

        self.lowcheck_2 = QCheckBox(self.layoutWidget_8)
        self.lowcheck_2.setObjectName(u"lowcheck_2")
        self.lowcheck_2.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 25px")
        self.lowcheck_2.setChecked(True)

        self.horizontalLayout_10.addWidget(self.lowcheck_2)

        self.searchlabel_2 = QLabel(self.layoutWidget_8)
        self.searchlabel_2.setObjectName(u"searchlabel_2")
        self.searchlabel_2.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";")

        self.horizontalLayout_10.addWidget(self.searchlabel_2)

        self.customersearch_2 = QLineEdit(self.layoutWidget_8)
        self.customersearch_2.setObjectName(u"customersearch_2")
        self.customersearch_2.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";")

        self.horizontalLayout_10.addWidget(self.customersearch_2)

        self.layoutWidget_9 = QWidget(self.filters_2)
        self.layoutWidget_9.setObjectName(u"layoutWidget_9")
        self.layoutWidget_9.setGeometry(QRect(10, 50, 961, 28))
        self.horizontalLayout_11 = QHBoxLayout(self.layoutWidget_9)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.label_10 = QLabel(self.layoutWidget_9)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 5px")

        self.horizontalLayout_11.addWidget(self.label_10)

        self.label_12 = QLabel(self.layoutWidget_9)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"paddint-left: 5px")

        self.horizontalLayout_11.addWidget(self.label_12)

        self.totalfrom_2 = QDoubleSpinBox(self.layoutWidget_9)
        self.totalfrom_2.setObjectName(u"totalfrom_2")
        sizePolicy.setHeightForWidth(self.totalfrom_2.sizePolicy().hasHeightForWidth())
        self.totalfrom_2.setSizePolicy(sizePolicy)
        self.totalfrom_2.setMaximumSize(QSize(100, 16777215))

        self.horizontalLayout_11.addWidget(self.totalfrom_2)

        self.label_13 = QLabel(self.layoutWidget_9)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-left: 5px")

        self.horizontalLayout_11.addWidget(self.label_13)

        self.totalto_2 = QDoubleSpinBox(self.layoutWidget_9)
        self.totalto_2.setObjectName(u"totalto_2")
        sizePolicy.setHeightForWidth(self.totalto_2.sizePolicy().hasHeightForWidth())
        self.totalto_2.setSizePolicy(sizePolicy)
        self.totalto_2.setMinimumSize(QSize(15, 0))
        self.totalto_2.setMaximumSize(QSize(100, 16777215))
        self.totalto_2.setBaseSize(QSize(0, 0))

        self.horizontalLayout_11.addWidget(self.totalto_2)

        self.lastactivitycheck_2 = QCheckBox(self.layoutWidget_9)
        self.lastactivitycheck_2.setObjectName(u"lastactivitycheck_2")
        self.lastactivitycheck_2.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-right: 5px;\n"
"padding-left: 10px;\n"
"")
        self.lastactivitycheck_2.setChecked(True)
        self.lastactivitycheck_2.setTristate(False)

        self.horizontalLayout_11.addWidget(self.lastactivitycheck_2)

        self.label_14 = QLabel(self.layoutWidget_9)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-left:5px;\n"
"padding-right:0px")

        self.horizontalLayout_11.addWidget(self.label_14)

        self.datefrom_2 = QDateEdit(self.layoutWidget_9)
        self.datefrom_2.setObjectName(u"datefrom_2")

        self.horizontalLayout_11.addWidget(self.datefrom_2)

        self.label_15 = QLabel(self.layoutWidget_9)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"padding-left: 4px")

        self.horizontalLayout_11.addWidget(self.label_15)

        self.dateto_2 = QDateEdit(self.layoutWidget_9)
        self.dateto_2.setObjectName(u"dateto_2")

        self.horizontalLayout_11.addWidget(self.dateto_2)

        self.applybtn = QPushButton(self.layoutWidget_9)
        self.applybtn.setObjectName(u"applybtn")
        sizePolicy.setHeightForWidth(self.applybtn.sizePolicy().hasHeightForWidth())
        self.applybtn.setSizePolicy(sizePolicy)
        self.applybtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.applybtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(59, 59, 59);\n"
"border-radius: 5px;\n"
"font: 9pt \"Microsoft YaHei UI\";\n"
"border: 1px solid rgb(65,65,65)\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"color: rgb(255,255,255)\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(69, 69, 69);\n"
"}")

        self.horizontalLayout_11.addWidget(self.applybtn)

        self.resetbtn = QPushButton(self.layoutWidget_9)
        self.resetbtn.setObjectName(u"resetbtn")
        sizePolicy.setHeightForWidth(self.resetbtn.sizePolicy().hasHeightForWidth())
        self.resetbtn.setSizePolicy(sizePolicy)
        self.resetbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.resetbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(59, 59, 59);\n"
"border-radius: 5px;\n"
"font: 9pt \"Microsoft YaHei UI\";\n"
"border: 1px solid rgb(65,65,65)\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"color: rgb(255,255,255)\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(69, 69, 69);\n"
"}")

        self.horizontalLayout_11.addWidget(self.resetbtn)

        self.label_16 = QLabel(self.riskreportspage)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setGeometry(QRect(20, 100, 211, 26))
        self.label_16.setStyleSheet(u"font: 9pt bold \"Segoe UI Black\";\n"
"background-color: rgba(68, 68, 68, 0);")
        self.customerstable_2 = QTableWidget(self.riskreportspage)
        self.customerstable_2.setObjectName(u"customerstable_2")
        self.customerstable_2.setGeometry(QRect(20, 120, 981, 371))
        self.exportbtn_2 = QPushButton(self.riskreportspage)
        self.exportbtn_2.setObjectName(u"exportbtn_2")
        self.exportbtn_2.setGeometry(QRect(900, 500, 101, 21))
        sizePolicy1.setHeightForWidth(self.exportbtn_2.sizePolicy().hasHeightForWidth())
        self.exportbtn_2.setSizePolicy(sizePolicy1)
        self.exportbtn_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.exportbtn_2.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(59, 59, 59);\n"
"border-radius: 5px;\n"
"font: 9pt \"Microsoft YaHei UI\";\n"
"border: 1px solid rgb(65,65,65)\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"color: rgb(255,255,255)\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(69, 69, 69);\n"
"}")
        self.stackedWidget.addWidget(self.riskreportspage)
        self.riskreportswindow = QPushButton(self.centralwidget)
        self.buttonGroup = QButtonGroup(manager_window)
        self.buttonGroup.setObjectName(u"buttonGroup")
        self.buttonGroup.addButton(self.riskreportswindow)
        self.riskreportswindow.setObjectName(u"riskreportswindow")
        self.riskreportswindow.setGeometry(QRect(90, 40, 71, 41))
        self.riskreportswindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.riskreportswindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(40, 40, 40);\n"
"border-radius: 5px;\n"
"padding-bottom: 10px;\n"
"font: 9pt \"Microsoft YaHei UI\";\n"
"color: rgb(200, 200, 200);\n"
"border: 1.4px solid rgb(60,60,60)\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"color: rgb(255,255,255)\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(69, 69, 69);\n"
"color: rgb(255, 255, 255);\n"
"}")
        self.riskreportswindow.setCheckable(True)
        self.customerswindow = QPushButton(self.centralwidget)
        self.buttonGroup.addButton(self.customerswindow)
        self.customerswindow.setObjectName(u"customerswindow")
        self.customerswindow.setGeometry(QRect(0, 40, 91, 41))
        self.customerswindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.customerswindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(40, 40, 40);\n"
"border-radius: 5px;\n"
"padding-bottom: 10px;\n"
"font: 9pt \"Microsoft YaHei UI\";\n"
"color: rgb(200, 200, 200);\n"
"border: 1.4px solid rgb(60,60,60)\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"color: rgb(255,255,255)\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(69, 69, 69);\n"
"color: rgb(255, 255, 255);\n"
"}")
        self.customerswindow.setCheckable(True)
        self.customerswindow.setChecked(True)
        self.aiwindow = QPushButton(self.centralwidget)
        self.aiwindow.setObjectName(u"aiwindow")
        self.aiwindow.setGeometry(QRect(890, 40, 131, 41))
        self.aiwindow.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.aiwindow.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(40, 40, 40);\n"
"border-radius: 5px;\n"
"padding-bottom: 10px;\n"
"font: 9pt \"Microsoft YaHei UI\";\n"
"color: rgb(200, 200, 200);\n"
"border: 1.4px solid rgb(60,60,60)\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"color: rgb(255,255,255)\n"
"}\n"
"\n"
"QPushButton:checked{\n"
"background-color: rgb(69, 69, 69);\n"
"color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(69, 69, 69);\n"
"}")
        self.aiwindow.setCheckable(False)
        self.accountbtn = QPushButton(self.centralwidget)
        self.accountbtn.setObjectName(u"accountbtn")
        self.accountbtn.setGeometry(QRect(0, 0, 91, 41))
        self.accountbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.accountbtn.setStyleSheet(u"QPushButton{\n"
"background-color: rgba(59, 59, 59, 0);\n"
"border-radius: 5px;\n"
"font: 11pt \"Microsoft YaHei UI\";\n"
"\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"color: rgb(255,255,255)\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(69, 69, 69);\n"
"}")
        manager_window.setCentralWidget(self.centralwidget)
        self.aiwindow.raise_()
        self.riskreportswindow.raise_()
        self.customerswindow.raise_()
        self.stackedWidget.raise_()
        self.accountbtn.raise_()

        self.retranslateUi(manager_window)

        self.stackedWidget.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(manager_window)
    # setupUi

    def retranslateUi(self, manager_window):
        manager_window.setWindowTitle(QCoreApplication.translate("manager_window", u"MainWindow", None))
        self.filters.setTitle(QCoreApplication.translate("manager_window", u"\u0424\u0438\u043b\u044c\u0442\u0440\u044b", None))
        self.risklabel.setText(QCoreApplication.translate("manager_window", u"\u0420\u0438\u0441\u043a:", None))
        self.highcheck.setText(QCoreApplication.translate("manager_window", u"\u0412\u044b\u0441\u043e\u043a\u0438\u0439", None))
        self.mediumcheck.setText(QCoreApplication.translate("manager_window", u"\u0421\u0440\u0435\u0434\u043d\u0438\u0439", None))
        self.lowcheck.setText(QCoreApplication.translate("manager_window", u"\u041d\u0438\u0437\u043a\u0438\u0439", None))
        self.searchlabel.setText(QCoreApplication.translate("manager_window", u"\u041f\u043e\u0438\u0441\u043a:", None))
        self.customersearch.setText("")
        self.customersearch.setPlaceholderText(QCoreApplication.translate("manager_window", u"ID \u043a\u043b\u0438\u0435\u043d\u0442\u0430 \u0438\u043b\u0438 \u0438\u043c\u044f", None))
        self.label_11.setText(QCoreApplication.translate("manager_window", u"\u0421\u0443\u043c\u043c\u0430", None))
        self.label_18.setText(QCoreApplication.translate("manager_window", u"\u043e\u0442", None))
        self.totalfrom.setSpecialValueText(QCoreApplication.translate("manager_window", u"\u043b\u044e\u0431\u0430\u044f", None))
        self.label_19.setText(QCoreApplication.translate("manager_window", u"\u0434\u043e", None))
        self.totalto.setSpecialValueText(QCoreApplication.translate("manager_window", u"\u043b\u044e\u0431\u0430\u044f", None))
        self.lastactivitycheck.setText(QCoreApplication.translate("manager_window", u"\u041f\u043e\u0441\u043b\u0435\u0434\u043d\u044f\u044f \u0430\u043a\u0442\u0438\u0432\u043d\u043e\u0441\u0442\u044c", None))
        self.label_20.setText(QCoreApplication.translate("manager_window", u"c", None))
        self.datefrom.setDisplayFormat(QCoreApplication.translate("manager_window", u"yyyy-MM-dd", None))
        self.label_21.setText(QCoreApplication.translate("manager_window", u"\u043f\u043e", None))
        self.dateto_3.setDisplayFormat(QCoreApplication.translate("manager_window", u"yyyy-MM-dd", None))
        self.applybtn_2.setText(QCoreApplication.translate("manager_window", u"\u041f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c", None))
        self.resetbtn_2.setText(QCoreApplication.translate("manager_window", u"\u0421\u0431\u0440\u043e\u0441\u0438\u0442\u044c", None))
        self.transactionbtn.setText(QCoreApplication.translate("manager_window", u"\u0422\u0440\u0430\u043d\u0437\u0430\u043a\u0446\u0438\u0438", None))
        self.exportbtn.setText(QCoreApplication.translate("manager_window", u"\u042d\u043a\u0441\u043f\u043e\u0440\u0442 \u0432 .xlsx", None))
        self.filters_2.setTitle(QCoreApplication.translate("manager_window", u"\u0424\u0438\u043b\u044c\u0442\u0440\u044b", None))
        self.risklabel_2.setText(QCoreApplication.translate("manager_window", u"\u0420\u0438\u0441\u043a:", None))
        self.highcheck_2.setText(QCoreApplication.translate("manager_window", u"\u0412\u044b\u0441\u043e\u043a\u0438\u0439", None))
        self.mediumcheck_2.setText(QCoreApplication.translate("manager_window", u"\u0421\u0440\u0435\u0434\u043d\u0438\u0439", None))
        self.lowcheck_2.setText(QCoreApplication.translate("manager_window", u"\u041d\u0438\u0437\u043a\u0438\u0439", None))
        self.searchlabel_2.setText(QCoreApplication.translate("manager_window", u"\u041f\u043e\u0438\u0441\u043a:", None))
        self.customersearch_2.setText("")
        self.customersearch_2.setPlaceholderText(QCoreApplication.translate("manager_window", u"ID \u043a\u043b\u0438\u0435\u043d\u0442\u0430 \u0438\u043b\u0438 \u0438\u043c\u044f", None))
        self.label_10.setText(QCoreApplication.translate("manager_window", u"\u0421\u0443\u043c\u043c\u0430", None))
        self.label_12.setText(QCoreApplication.translate("manager_window", u"\u043e\u0442", None))
        self.totalfrom_2.setSpecialValueText(QCoreApplication.translate("manager_window", u"\u043b\u044e\u0431\u0430\u044f", None))
        self.label_13.setText(QCoreApplication.translate("manager_window", u"\u0434\u043e", None))
        self.totalto_2.setSpecialValueText(QCoreApplication.translate("manager_window", u"\u043b\u044e\u0431\u0430\u044f", None))
        self.lastactivitycheck_2.setText(QCoreApplication.translate("manager_window", u"\u041f\u043e\u0441\u043b\u0435\u0434\u043d\u044f\u044f \u0430\u043a\u0442\u0438\u0432\u043d\u043e\u0441\u0442\u044c", None))
        self.label_14.setText(QCoreApplication.translate("manager_window", u"c", None))
        self.datefrom_2.setDisplayFormat(QCoreApplication.translate("manager_window", u"yyyy-MM-dd", None))
        self.label_15.setText(QCoreApplication.translate("manager_window", u"\u043f\u043e", None))
        self.dateto_2.setDisplayFormat(QCoreApplication.translate("manager_window", u"yyyy-MM-dd", None))
        self.applybtn.setText(QCoreApplication.translate("manager_window", u"\u041f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c", None))
        self.resetbtn.setText(QCoreApplication.translate("manager_window", u"\u0421\u0431\u0440\u043e\u0441\u0438\u0442\u044c", None))
        self.label_16.setText(QCoreApplication.translate("manager_window", u"\u041a\u043b\u0438\u0435\u043d\u0442\u044b \u043f\u043e \u0433\u0440\u0443\u043f\u043f\u0430\u043c \u0440\u0438\u0441\u043a\u0430:", None))
        self.exportbtn_2.setText(QCoreApplication.translate("manager_window", u"\u042d\u043a\u0441\u043f\u043e\u0440\u0442 \u0432 .xlsx", None))
        self.riskreportswindow.setText(QCoreApplication.translate("manager_window", u"\u041e\u0442\u0447\u0451\u0442", None))
        self.customerswindow.setText(QCoreApplication.translate("manager_window", u"\u041a\u043b\u0438\u0435\u043d\u0442\u044b", None))
        self.aiwindow.setText(QCoreApplication.translate("manager_window", u"\u0418\u0418-\u0430\u0441\u0441\u0438\u0441\u0442\u0435\u043d\u0442", None))
        self.accountbtn.setText(QCoreApplication.translate("manager_window", u"\u0410\u043a\u043a\u0430\u0443\u043d\u0442", None))
    # retranslateUi

