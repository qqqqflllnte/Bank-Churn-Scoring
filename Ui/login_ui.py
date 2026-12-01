# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QVBoxLayout, QWidget)
import resources_rc

class Ui_LoginMenu(object):
    def setupUi(self, LoginMenu):
        if not LoginMenu.objectName():
            LoginMenu.setObjectName(u"LoginMenu")
        LoginMenu.setEnabled(True)
        LoginMenu.resize(600, 400)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(LoginMenu.sizePolicy().hasHeightForWidth())
        LoginMenu.setSizePolicy(sizePolicy)
        LoginMenu.setMinimumSize(QSize(600, 400))
        LoginMenu.setMaximumSize(QSize(600, 400))
        LoginMenu.setStyleSheet(u"background-color: rgb(40, 40, 40);")
        self.Logo = QLabel(LoginMenu)
        self.Logo.setObjectName(u"Logo")
        self.Logo.setGeometry(QRect(350, 100, 220, 220))
        self.Logo.setStyleSheet(u"background-color: rgba(255, 255, 255, 0);")
        self.Logo.setPixmap(QPixmap(u":/res/Logo.svg"))
        self.Logo.setScaledContents(True)
        self.layoutWidget = QWidget(LoginMenu)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(30, 120, 281, 171))
        self.LoginEntry = QVBoxLayout(self.layoutWidget)
        self.LoginEntry.setObjectName(u"LoginEntry")
        self.LoginEntry.setContentsMargins(0, 0, 0, 0)
        self.LoginLabel = QLabel(self.layoutWidget)
        self.LoginLabel.setObjectName(u"LoginLabel")
        self.LoginLabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Microsoft YaHei UI\";")

        self.LoginEntry.addWidget(self.LoginLabel)

        self.Login_input = QLineEdit(self.layoutWidget)
        self.Login_input.setObjectName(u"Login_input")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.Login_input.sizePolicy().hasHeightForWidth())
        self.Login_input.setSizePolicy(sizePolicy1)
        self.Login_input.setStyleSheet(u"background-color: rgb(59, 59, 59);\n"
"border-radius: 5px;")

        self.LoginEntry.addWidget(self.Login_input)

        self.PasswordLabel = QLabel(self.layoutWidget)
        self.PasswordLabel.setObjectName(u"PasswordLabel")
        self.PasswordLabel.setStyleSheet(u"background-color: rgba(68, 68, 68);\n"
"font: 11pt \"Microsoft YaHei UI\";")

        self.LoginEntry.addWidget(self.PasswordLabel)

        self.Password_input = QLineEdit(self.layoutWidget)
        self.Password_input.setObjectName(u"Password_input")
        sizePolicy1.setHeightForWidth(self.Password_input.sizePolicy().hasHeightForWidth())
        self.Password_input.setSizePolicy(sizePolicy1)
        self.Password_input.setStyleSheet(u"background-color: rgb(59, 59, 59);\n"
"border-radius: 5px")
        self.Password_input.setEchoMode(QLineEdit.EchoMode.Password)

        self.LoginEntry.addWidget(self.Password_input)

        self.LoginButton = QPushButton(self.layoutWidget)
        self.LoginButton.setObjectName(u"LoginButton")
        self.LoginButton.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(59, 59, 59);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"margin-top: 11px;\n"
"font: 10pt \"Microsoft YaHei UI\";\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"background-color: rgb(64, 64, 64);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"background-color: rgb(69, 69, 69);\n"
"}")

        self.LoginEntry.addWidget(self.LoginButton)

        self.layoutWidget1 = QWidget(LoginMenu)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(30, 10, 191, 66))
        self.Names = QVBoxLayout(self.layoutWidget1)
        self.Names.setObjectName(u"Names")
        self.Names.setContentsMargins(0, 0, 0, 0)
        self.Name = QLabel(self.layoutWidget1)
        self.Name.setObjectName(u"Name")
        font = QFont()
        font.setFamilies([u"13 Segoe UI Black"])
        font.setPointSize(24)
        font.setBold(False)
        font.setItalic(False)
        font.setUnderline(False)
        font.setStrikeOut(False)
        self.Name.setFont(font)
        self.Name.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 24pt bold \"Segoe UI Black\";")

        self.Names.addWidget(self.Name)

        self.Desc = QLabel(self.layoutWidget1)
        self.Desc.setObjectName(u"Desc")
        font1 = QFont()
        font1.setFamilies([u"13 Segoe UI Black"])
        font1.setPointSize(12)
        font1.setBold(False)
        font1.setItalic(False)
        font1.setUnderline(False)
        font1.setStrikeOut(False)
        self.Desc.setFont(font1)
        self.Desc.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 12pt bold \"Segoe UI Black\";\n"
"color: rgb(203, 203, 203);")

        self.Names.addWidget(self.Desc)


        self.retranslateUi(LoginMenu)

        QMetaObject.connectSlotsByName(LoginMenu)
    # setupUi

    def retranslateUi(self, LoginMenu):
        LoginMenu.setWindowTitle(QCoreApplication.translate("LoginMenu", u"Dialog", None))
        self.Logo.setText("")
        self.LoginLabel.setText(QCoreApplication.translate("LoginMenu", u"\u041b\u043e\u0433\u0438\u043d", None))
        self.Login_input.setPlaceholderText(QCoreApplication.translate("LoginMenu", u"analyst", None))
        self.PasswordLabel.setText(QCoreApplication.translate("LoginMenu", u"\u041f\u0430\u0440\u043e\u043b\u044c", None))
        self.Password_input.setPlaceholderText(QCoreApplication.translate("LoginMenu", u"123", None))
        self.LoginButton.setText(QCoreApplication.translate("LoginMenu", u"\u0412\u043e\u0439\u0442\u0438", None))
        self.Name.setText(QCoreApplication.translate("LoginMenu", u"\u0412\u0435\u043a\u0442\u043e\u0440", None))
        self.Desc.setText(QCoreApplication.translate("LoginMenu", u"\u0421\u043a\u043e\u0440\u0438\u043d\u0433 \u043e\u0442\u0442\u043e\u043a\u0430 \u043a\u043b\u0438\u0435\u043d\u0442\u043e\u0432", None))
    # retranslateUi

