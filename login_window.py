from PySide6.QtWidgets import QDialog, QMessageBox, QApplication
import sqlite3
from Ui.login_ui import Ui_LoginMenu
import sys
from admin_window import AdminWindow
from analyst_window import AnalystWindow
from manager_window import ManagerWindow

DB_PATH = "db/churn.db"

class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_LoginMenu()
        self.ui.setupUi(self)
        self.setWindowTitle(f"Логин")
        self.ui.LoginButton.clicked.connect(self.try_login)

    def try_login(self):
        username = self.ui.Login_input.text().strip()  
        password = self.ui.Password_input.text().strip()

        role = self.check_credentials(username, password)
        if role is None:
            QMessageBox.warning(self, "Ошибка", "Неверный логин или пароль")
            return

        if role == "manager":
            self.win = ManagerWindow(username)
        elif role == "analyst":
            self.win = AnalystWindow(username)
        elif role == "admin":
            self.win = AdminWindow(username)
        self.win.show()
        self.close()

    def check_credentials(self, username, password):
        try:
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute(
                "SELECT role FROM users WHERE username=? AND password=? and status='Active'",
                (username, password)
            )
            row = cur.fetchone()
            conn.close()
            return row[0] if row else None
        except Exception:
            return None

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())