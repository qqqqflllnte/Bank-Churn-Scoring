import sys
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication
from login_window import LoginWindow

def main():
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("images/logo.ico")) 

    window = LoginWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()