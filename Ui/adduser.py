# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'adduser.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(300, 200)
        Dialog.setMinimumSize(QSize(300, 200))
        Dialog.setMaximumSize(QSize(300, 200))
        Dialog.setStyleSheet(u"\n"
"background-color: rgb(255, 255, 255);\n"
"color:black;")
        self.cancel = QPushButton(Dialog)
        self.cancel.setObjectName(u"cancel")
        self.cancel.setGeometry(QRect(10, 150, 131, 31))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.cancel.sizePolicy().hasHeightForWidth())
        self.cancel.setSizePolicy(sizePolicy)
        self.cancel.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.cancel.setStyleSheet(u"QPushButton{\n"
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
        self.addbtn = QPushButton(Dialog)
        self.addbtn.setObjectName(u"addbtn")
        self.addbtn.setGeometry(QRect(160, 150, 131, 31))
        sizePolicy.setHeightForWidth(self.addbtn.sizePolicy().hasHeightForWidth())
        self.addbtn.setSizePolicy(sizePolicy)
        self.addbtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.addbtn.setStyleSheet(u"QPushButton{\n"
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
        self.layoutWidget = QWidget(Dialog)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(10, 10, 281, 121))
        self.verticalLayout = QVBoxLayout(self.layoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label = QLabel(self.layoutWidget)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout.addWidget(self.label)

        self.nameinput = QLineEdit(self.layoutWidget)
        self.nameinput.setObjectName(u"nameinput")
        self.nameinput.setStyleSheet(u"\n"
"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")

        self.horizontalLayout.addWidget(self.nameinput)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_2 = QLabel(self.layoutWidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_2.addWidget(self.label_2)

        self.passwordinput = QLineEdit(self.layoutWidget)
        self.passwordinput.setObjectName(u"passwordinput")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.passwordinput.sizePolicy().hasHeightForWidth())
        self.passwordinput.setSizePolicy(sizePolicy1)
        self.passwordinput.setStyleSheet(u"\n"
"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;\n"
"")

        self.horizontalLayout_2.addWidget(self.passwordinput)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_3 = QLabel(self.layoutWidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"background-color: rgba(68, 68, 68, 0);\n"
"font: 11pt \"Roboto light\";\n"
"color: black;")

        self.horizontalLayout_3.addWidget(self.label_3)

        self.roles = QComboBox(self.layoutWidget)
        self.roles.addItem("")
        self.roles.addItem("")
        self.roles.addItem("")
        self.roles.setObjectName(u"roles")
        sizePolicy1.setHeightForWidth(self.roles.sizePolicy().hasHeightForWidth())
        self.roles.setSizePolicy(sizePolicy1)
        self.roles.setStyleSheet(u"QComboBox {\n"
"    color: black;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: white;    \n"
"    color: black; \n"
"    border: 1px solid #3498db;\n"
"    selection-background-color: #3498db;\n"
"    selection-color: #ffffff; \n"
"    outline: 0px;     \n"
"}\n"
"")

        self.horizontalLayout_3.addWidget(self.roles)


        self.verticalLayout.addLayout(self.horizontalLayout_3)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.cancel.setText(QCoreApplication.translate("Dialog", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
        self.addbtn.setText(QCoreApplication.translate("Dialog", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"\u0418\u043c\u044f \u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u044f (\u041b\u043e\u0433\u0438\u043d):", None))
        self.nameinput.setPlaceholderText(QCoreApplication.translate("Dialog", u"anton", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"\u041f\u0430\u0440\u043e\u043b\u044c:", None))
        self.passwordinput.setPlaceholderText(QCoreApplication.translate("Dialog", u"123qwertyuiop", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"\u0420\u043e\u043b\u044c:", None))
        self.roles.setItemText(0, QCoreApplication.translate("Dialog", u"admin", None))
        self.roles.setItemText(1, QCoreApplication.translate("Dialog", u"analyst", None))
        self.roles.setItemText(2, QCoreApplication.translate("Dialog", u"manager", None))

    # retranslateUi

