import sys
from PySide6.QtWidgets import QApplication
from login_window import LoginWindow

def main():
    app = QApplication(sys.argv)
    app.setStyleSheet("""
    QMessageBox {
        background-color: #ffffff;
    }
    QMessageBox QLabel {
        color: #000000;
    }
    QMessageBox QPushButton {
        color: #000000;
        background-color: #e1e1e1;
        border: 1px solid #adadad;
        padding: 4px 16px;
        border-radius: 3px;
    }
    QMessageBox QPushButton:hover {
        background-color: #e5f1fb;
        border-color: #0078d7;
    }
""")
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()