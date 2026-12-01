from Ui.adduser import Ui_Dialog
from PySide6.QtWidgets import QDialog, QMessageBox


class AddUserDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.username = ""
        self.password = ""
        self.role = ""


        self.ui.addbtn.clicked.connect(self.save_and_close)
        self.ui.cancel.clicked.connect(self.reject)

    def save_and_close(self):
        username = self.ui.nameinput.text().strip()
        password = self.ui.passwordinput.text().strip()
        role = self.ui.roles.currentText()
        if not username or not password:
            QMessageBox.warning(self, "Ошибка", "Заполните логин и пароль")
            return
        QMessageBox.information(
            self, "Успех", "Пользователь был успешно добавлен в базу"
        )
        self.username = username
        self.password = password
        self.role = role
        self.accept()