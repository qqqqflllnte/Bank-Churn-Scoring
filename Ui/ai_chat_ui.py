# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'aichat.ui'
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
from PySide6.QtWidgets import (QApplication, QLineEdit, QListWidget, QListWidgetItem,
    QPushButton, QSizePolicy, QWidget)
import resources_rc

class Ui_AiChat(object):
    def setupUi(self, AiChat):
        if not AiChat.objectName():
            AiChat.setObjectName(u"AiChat")
        AiChat.resize(500, 900)
        AiChat.setMinimumSize(QSize(500, 900))
        AiChat.setMaximumSize(QSize(500, 900))
        AiChat.setStyleSheet(u"background-color: white")
        self.inputmsg = QLineEdit(AiChat)
        self.inputmsg.setObjectName(u"inputmsg")
        self.inputmsg.setGeometry(QRect(10, 860, 441, 31))
        self.inputmsg.setStyleSheet(u"border: 1px solid rgb(180, 190, 193);\n"
"color:black;\n"
"")
        self.sendmsgbtn = QPushButton(AiChat)
        self.sendmsgbtn.setObjectName(u"sendmsgbtn")
        self.sendmsgbtn.setGeometry(QRect(460, 860, 31, 31))
        self.sendmsgbtn.setStyleSheet(u"QPushButton{\n"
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
        icon.addFile(u":/res/send_24dp_E3E3E3_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.sendmsgbtn.setIcon(icon)
        self.listWidget = QListWidget(AiChat)
        self.listWidget.setObjectName(u"listWidget")
        self.listWidget.setGeometry(QRect(10, 10, 481, 841))
        self.listWidget.setStyleSheet(u"border: 1px solid rgb(180, 190, 193);\n"
"font: 11pt \"Roboto light\";\n"
"color:black;")

        self.retranslateUi(AiChat)

        QMetaObject.connectSlotsByName(AiChat)
    # setupUi

    def retranslateUi(self, AiChat):
        AiChat.setWindowTitle(QCoreApplication.translate("AiChat", u"Form", None))
        self.inputmsg.setPlaceholderText(QCoreApplication.translate("AiChat", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u0437\u0430\u043f\u0440\u043e\u0441 (\u043d\u0430\u043f\u0440\u0438\u043c\u0435\u0440: \u0427\u0442\u043e \u0434\u0435\u043b\u0430\u0442\u044c \u0441 \u043a\u043b\u0438\u0435\u043d\u0442\u043e\u043c \u04210001?)", None))
        self.sendmsgbtn.setText("")
    # retranslateUi

