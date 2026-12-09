# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QVBoxLayout, QWidget)
import resources_rc
import resources_rc

class Ui_LoginMenu(object):
    def setupUi(self, LoginMenu):
        if not LoginMenu.objectName():
            LoginMenu.setObjectName(u"LoginMenu")
        LoginMenu.setEnabled(True)
        LoginMenu.resize(800, 600)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(LoginMenu.sizePolicy().hasHeightForWidth())
        LoginMenu.setSizePolicy(sizePolicy)
        LoginMenu.setMinimumSize(QSize(800, 600))
        LoginMenu.setMaximumSize(QSize(800, 600))
        LoginMenu.setStyleSheet(u"background-color: white")
        self.Logo = QLabel(LoginMenu)
        self.Logo.setObjectName(u"Logo")
        self.Logo.setGeometry(QRect(450, 160, 341, 331))
        self.Logo.setStyleSheet(u"background-color: rgba(255, 255, 255, 0);")
        self.Logo.setPixmap(QPixmap(u":/res/Logo.svg"))
        self.Logo.setScaledContents(True)
        self.layoutWidget = QWidget(LoginMenu)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(30, 30, 381, 101))
        self.Names = QVBoxLayout(self.layoutWidget)
        self.Names.setObjectName(u"Names")
        self.Names.setContentsMargins(0, 0, 0, 0)
        self.Name = QLabel(self.layoutWidget)
        self.Name.setObjectName(u"Name")
        font = QFont()
        font.setFamilies([u"13 Roboto Medium"])
        font.setPointSize(32)
        font.setBold(False)
        font.setItalic(False)
        font.setUnderline(False)
        font.setStrikeOut(False)
        self.Name.setFont(font)
        self.Name.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 32pt bold \"Roboto Medium\";\n"
"color: rgb(0, 0, 0);")

        self.Names.addWidget(self.Name)

        self.Desc = QLabel(self.layoutWidget)
        self.Desc.setObjectName(u"Desc")
        font1 = QFont()
        font1.setFamilies([u"Roboto light"])
        font1.setPointSize(24)
        font1.setBold(False)
        font1.setItalic(False)
        font1.setUnderline(False)
        font1.setStrikeOut(False)
        self.Desc.setFont(font1)
        self.Desc.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 24pt \"Roboto light\";\n"
"color: rgb(0, 0, 0);")

        self.Names.addWidget(self.Desc)

        self.layoutWidget1 = QWidget(LoginMenu)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(30, 210, 401, 231))
        self.verticalLayout = QVBoxLayout(self.layoutWidget1)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.LoginLabel = QLabel(self.layoutWidget1)
        self.LoginLabel.setObjectName(u"LoginLabel")
        self.LoginLabel.setMinimumSize(QSize(0, 20))
        self.LoginLabel.setMaximumSize(QSize(16777215, 20))
        self.LoginLabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.verticalLayout.addWidget(self.LoginLabel)

        self.Login_input = QLineEdit(self.layoutWidget1)
        self.Login_input.setObjectName(u"Login_input")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.Login_input.sizePolicy().hasHeightForWidth())
        self.Login_input.setSizePolicy(sizePolicy1)
        self.Login_input.setMinimumSize(QSize(0, 35))
        self.Login_input.setMaximumSize(QSize(16777215, 35))
        self.Login_input.setStyleSheet(u"QLineEdit {\n"
"    border: 1px solid rgb(210, 215, 217);\n"
"    border-radius: 4px;\n"
"    padding: 6px 10px;\n"
"    background-color: rgb(255, 255, 255);\n"
"    color: rgb(33, 37, 41);\n"
"    font-size: 13px;\n"
"	font: 10pt \"Roboto light\";\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 1px solid rgb(13, 110, 108);  /* \u0411\u0438\u0440\u044e\u0437\u043e\u0432\u044b\u0439 \u043f\u0440\u0438 \u0444\u043e\u043a\u0443\u0441\u0435 */\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QLineEdit:hover {\n"
"    border: 1px solid rgb(180, 190, 193);\n"
"}\n"
"")

        self.verticalLayout.addWidget(self.Login_input)

        self.PasswordLabel = QLabel(self.layoutWidget1)
        self.PasswordLabel.setObjectName(u"PasswordLabel")
        self.PasswordLabel.setMinimumSize(QSize(0, 20))
        self.PasswordLabel.setMaximumSize(QSize(16777215, 20))
        self.PasswordLabel.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"padding-up:10px")

        self.verticalLayout.addWidget(self.PasswordLabel)

        self.Password_input = QLineEdit(self.layoutWidget1)
        self.Password_input.setObjectName(u"Password_input")
        sizePolicy1.setHeightForWidth(self.Password_input.sizePolicy().hasHeightForWidth())
        self.Password_input.setSizePolicy(sizePolicy1)
        self.Password_input.setMinimumSize(QSize(0, 35))
        self.Password_input.setMaximumSize(QSize(16777215, 35))
        self.Password_input.setStyleSheet(u"QLineEdit {\n"
"    border: 1px solid rgb(210, 215, 217);\n"
"    border-radius: 4px;\n"
"    padding: 6px 10px;\n"
"    background-color: rgb(255, 255, 255);\n"
"    color: rgb(33, 37, 41);\n"
"    font-size: 13px;\n"
"	font: 10pt \"Roboto light\";\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 1px solid rgb(13, 110, 108);  /* \u0411\u0438\u0440\u044e\u0437\u043e\u0432\u044b\u0439 \u043f\u0440\u0438 \u0444\u043e\u043a\u0443\u0441\u0435 */\n"
"    background-color: rgb(255, 255, 255);\n"
"}\n"
"\n"
"QLineEdit:hover {\n"
"    border: 1px solid rgb(180, 190, 193);\n"
"}\n"
"")
        self.Password_input.setEchoMode(QLineEdit.EchoMode.Password)

        self.verticalLayout.addWidget(self.Password_input)

        self.LoginButton = QPushButton(self.layoutWidget1)
        self.LoginButton.setObjectName(u"LoginButton")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Maximum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.LoginButton.sizePolicy().hasHeightForWidth())
        self.LoginButton.setSizePolicy(sizePolicy2)
        self.LoginButton.setMinimumSize(QSize(0, 40))
        self.LoginButton.setMaximumSize(QSize(500, 50))
        self.LoginButton.setStyleSheet(u"QPushButton{\n"
"background-color: rgb(13, 110, 108);\n"
"border-radius: 5px;\n"
"padding: 5px;\n"
"margin-top: 11px;\n"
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

        self.verticalLayout.addWidget(self.LoginButton)


        self.retranslateUi(LoginMenu)

        QMetaObject.connectSlotsByName(LoginMenu)
    # setupUi

    def retranslateUi(self, LoginMenu):
        LoginMenu.setWindowTitle(QCoreApplication.translate("LoginMenu", u"Dialog", None))
        self.Logo.setText("")
        self.Name.setText(QCoreApplication.translate("LoginMenu", u"\u0412\u0435\u043a\u0442\u043e\u0440", None))
        self.Desc.setText(QCoreApplication.translate("LoginMenu", u"\u0421\u043a\u043e\u0440\u0438\u043d\u0433 \u043e\u0442\u0442\u043e\u043a\u0430 \u043a\u043b\u0438\u0435\u043d\u0442\u043e\u0432", None))
        self.LoginLabel.setText(QCoreApplication.translate("LoginMenu", u"\u041b\u043e\u0433\u0438\u043d", None))
        self.Login_input.setPlaceholderText(QCoreApplication.translate("LoginMenu", u"analyst", None))
        self.PasswordLabel.setText(QCoreApplication.translate("LoginMenu", u"\u041f\u0430\u0440\u043e\u043b\u044c", None))
        self.Password_input.setPlaceholderText(QCoreApplication.translate("LoginMenu", u"123", None))
        self.LoginButton.setText(QCoreApplication.translate("LoginMenu", u"\u0412\u043e\u0439\u0442\u0438", None))
    # retranslateUi

