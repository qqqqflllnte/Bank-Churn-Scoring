from Ui.admin_ui import Ui_admin_window
from ai_assistant import AIAssistant
from ai_chat import UiChat
from adduser_window import AddUserDialog
from setting_manager import SettingManager
from calculate_churn import ChurnScorer
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtCore import QDate
from PySide6.QtWidgets import QMainWindow, QDialog, QMessageBox, QApplication, QFileDialog, QTableWidgetItem, QHeaderView, QAbstractItemView
from database import Data
import sys, os



class AdminWindow(QMainWindow):
    def __init__(self, username="admin"):
        super().__init__()
        self.ui = Ui_admin_window()
        self.ui.setupUi(self)
        self.settings = SettingManager()
        self.db = Data()
        self.scorer = ChurnScorer()
        self.ai_assistant = AIAssistant()
        self.current_user = username
        self.update_history_table()
        self.update_users_table()
        self.load_settings_to_ui()

        #ссылка, иначе окно закроется сразу же после откроытия
        self.chat_window = None

        self.ui.logout_btn.clicked.connect(self.logout)
        
        self.ui.stackedWidget.setCurrentIndex(0)

        self.ui.aiwindow.clicked.connect(self.open_chat)

        self.ui.loadfilebtn.clicked.connect(self.select_and_load)
        self.ui.resetdata_btn.clicked.connect(self.delete_data)
        self.ui.resethistory_btn.clicked.connect(self.delete_history)

        self.ui.savesettingsbtn.clicked.connect(self.save_settings_from_ui)
        self.ui.setdefbtn.clicked.connect(self.reset_settings_to_default)

#скоринг
        self.ui.startscoringbtn.clicked.connect(self.run_scoring)
        self.ui.applybtn_2.clicked.connect(self.apply_filters)
        self.ui.resetbtn_2.clicked.connect(self.reset_filters)
        self.ui.customerstable.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ui.customerstable.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.ui.customerstable.setFocusPolicy(Qt.FocusPolicy.NoFocus)

#смена страниц у стака
        self.ui.dataimportwindow.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(0))
        self.ui.scoringwindow.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(1))
        self.ui.customerswindow.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(2))
        self.ui.riskreportswindow.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(3))
        self.ui.adminwindow.clicked.connect(lambda: self.ui.stackedWidget.setCurrentIndex(4))

#история
        self.ui.historytable.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ui.historytable.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.ui.historytable.verticalHeader().setVisible(False)
        self.ui.historytable.setFocusPolicy(Qt.FocusPolicy.NoFocus)

#юзеры
        self.ui.deleteuserbtn.clicked.connect(self.delete_user_from_table)
        self.ui.adduserbtn.clicked.connect(self.open_add_user_dialog)
        self.ui.userstable.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ui.userstable.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.ui.userstable.verticalHeader().setVisible(False)
        self.ui.userstable.setFocusPolicy(Qt.FocusPolicy.NoFocus)


        self._center_window(offset_x=-200)
        
    
    def _center_window(self, offset_x=0, offset_y=0):
        screen = QApplication.primaryScreen().geometry()
        window_width = self.width()
        window_height = self.height()
        
        x = (screen.width() - window_width) // 2 + offset_x
        y = (screen.height() - window_height) // 2 + offset_y
        
        self.move(x, y)
        

#скоринг
    def run_scoring(self):
       rows = self.scorer.calculate_churn_table()
       self.update_scoring_table(rows)
       QMessageBox.information(
           self, "Скоринг завершён", f"Обработано клиентов: {len(rows)}"
       )

    def update_scoring_table(self, rows):
        table = self.ui.customerstable
        colors = {
            "Высокий": QColor(248, 215, 218),
            "Средний": QColor(255, 243, 205),
            "Низкий": QColor(212, 237, 218),
        }
        table.setRowCount(len(rows))
        table.setColumnCount(11)
        table.setHorizontalHeaderLabels([
            "ID Клиента",
            "Имя",
            "Риск",
            "Скоринг",
            "Частота",
            "Темп",
            "Регулярность",
            "Транзакции",
            "Общая сумма",
            "Сред. сумма",
            "Пос. операция",
        ])
        table.verticalHeader().setVisible(False)
        for r_idx, row in enumerate(rows):
            for c_idx, text in enumerate(row):
                item = QTableWidgetItem(text)
                item.setBackground(colors[row[2]])
                item.setForeground(QColor(0, 0, 0))
                table.setItem(r_idx, c_idx, item)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

    def load_initial_scoring_table(self):
        rows = self.scorer.calculate_churn_table()
        self.update_scoring_table(rows)


    def apply_filters(self):
        allowed_risks = []
        if self.ui.highcheck.isChecked():
            allowed_risks.append("Высокий")
        if self.ui.mediumcheck.isChecked():
            allowed_risks.append("Средний")
        if self.ui.lowcheck.isChecked():
            allowed_risks.append("Низкий")

        min_spin = self.ui.totalfrom
        max_spin = self.ui.totalto
        min_amt = (
            None if min_spin.value() == min_spin.minimum() else min_spin.value()
        )
        max_amt = (
            None if max_spin.value() == max_spin.minimum() else max_spin.value()
        )

        filters = {
            "risks": allowed_risks,
            "search": self.ui.customersearch.text().strip(),
            "min_amount": min_amt,
            "max_amount": max_amt,
            "use_dates": self.ui.lastactivitycheck.isChecked(),
            "date_from": self.ui.datefrom.date().toString("yyyy-MM-dd"),
            "date_to": self.ui.dateto_3.date().toString("yyyy-MM-dd"),
        }

        rows = self.scorer.calculate_churn_table(filters)
        self.update_scoring_table(rows)

    def reset_filters(self):
        self.ui.highcheck.setChecked(True)
        self.ui.mediumcheck.setChecked(True)
        self.ui.lowcheck.setChecked(True)
        self.ui.customersearch.clear()

        self.ui.totalfrom.setValue(self.ui.spin_min_amt.minimum())
        self.ui.totalto.setValue(self.ui.spin_max_amt.minimum())

        self.ui.lastactivitycheck.setChecked(False)
        self.ui.datefrom.setDate(QDate(2026, 6, 1))
        self.ui.dateto_3.setDate(QDate(2026, 12, 1))
        self.apply_filters()

#загрузка отчета
    def select_and_load(self):
            file_path, _ = QFileDialog.getOpenFileName(
               self, "Выберите CSV отчёт", "", "CSV Files (*.csv)"
            )
    
            if file_path:
              self.db.load_csv(file_path)

              file_name = os.path.basename(file_path)
              self.db.add_upload_log(file_name, self.current_user)

              self.update_history_table()
              QMessageBox.information(
                  self, "Готово", f"Файл {file_name} успешно загружен!"
              )


#история загрузок
    def update_history_table(self):
        logs = self.db.get_upload_logs_history()

        table = self.ui.historytable

        table.setRowCount(len(logs))
        table.setColumnCount(3)
        table.setHorizontalHeaderLabels(
            ["Дата и время", "Название файла", "Пользователь"]
        )

        for row_idx, (upload_date, file_name, user) in enumerate(logs):
            table.setItem(row_idx, 0, QTableWidgetItem(str(upload_date)))
            table.setItem(row_idx, 1, QTableWidgetItem(str(file_name)))
            table.setItem(row_idx, 2, QTableWidgetItem(str(user)))

        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

    def delete_data(self):
        deletdatareply = QMessageBox.question(
                    self,
                    "Подтверждение",
                    "Очистить данные загруженные до этого?",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                    QMessageBox.StandardButton.No
                )
        if deletdatareply == QMessageBox.StandardButton.Yes:
            warningreply = QMessageBox.question(
                self,
                "Подтверждение",
                "Вы точно хотите очистить все данные?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            if warningreply == QMessageBox.StandardButton.Yes:
                QMessageBox.information(
                    self,
                    "Готово", "Все данные очищены!" 
                )
                self.db.clear_data()
                self.update_scoring_table(rows)

    def delete_history(self):
        deletehistoryreply = QMessageBox.question(
                    self,
                    "Подтверждение",
                    "Очистить историю загрузок?",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                    QMessageBox.StandardButton.No
                )
        if deletehistoryreply == QMessageBox.StandardButton.Yes:
            warningreply = QMessageBox.question(
                self,
                "Подтверждение",
                "Вы точно хотите очистить историю загрузок?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            if warningreply == QMessageBox.StandardButton.Yes:
                QMessageBox.information(
                    self,
                    "Готово", "История очищена!" 
                )
                self.db.delete_history()
                self.update_history_table()


#юзеры
    def update_users_table(self):
        logs = self.db.get_users()

        table = self.ui.userstable

        table.setRowCount(len(logs))
        table.setColumnCount(4)
        table.setHorizontalHeaderLabels(
            ["Имя пользователя", "Роль", "Статус", "Дата создания"]
        )
        for row_idx, (username, role, status, date) in enumerate(logs):
            table.setItem(row_idx, 0, QTableWidgetItem(str(username)))
            table.setItem(row_idx, 1, QTableWidgetItem(str(role)))
            table.setItem(row_idx, 2, QTableWidgetItem(str(status)))
            table.setItem(row_idx, 3, QTableWidgetItem(str(date)))

        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

    def open_add_user_dialog(self):
        self.adduser = AddUserDialog(self)
        if self.adduser.exec():
            self.db.add_user(
            self.adduser.username,
            self.adduser.password,
            self.adduser.role
        )
        self.update_users_table()

    #английского не знаю, а писать фулл delete user from databsedaskdlajs - лень
    def delete_user_from_table(self):
        table = self.ui.userstable

        row = table.currentRow()
        if row == -1:
            QMessageBox.warning(
                self, "Ошибка", "Сначала выберите пользователя в таблице"
            )
            return

        username = table.item(row, 0).text()

        if username == self.current_user:
            QMessageBox.warning(
                self, "Запрещено", "Нельзя удалить самого себя"
            )
            return

        reply = QMessageBox.question(
            self, "Подтверждение", f"Вы точно хотите удалить пользователя '{username}'?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.db.delete_user(username)
            self.update_users_table()
            QMessageBox.information(
                self, "Готово", f"Пользователь '{username}' удалён"
            )

#конфиг критериев
    def load_settings_to_ui(self):
        s = self.settings.load_settings()
        self.ui.frequencyweight.setValue(s["frequency"])
        self.ui.periodicityweight.setValue(s["periodicity"])
        self.ui.regularityweight.setValue(s["regularity"])
        self.ui.targetamountweight.setValue(s["target_txns"])
        self.ui.ifhightrisk.setValue(s["high_risk"])
        self.ui.ifmediumrisk.setValue(s["medium_risk"])

    def save_settings_from_ui(self):
        data = {
            "frequency": round(self.ui.frequencyweight.value(), 2),
            "periodicity": round(self.ui.periodicityweight.value(), 2),
            "regularity": round(self.ui.regularityweight.value(), 2),
            "target_txns": round(self.ui.targetamountweight.value(), 2),
            "high_risk": round(self.ui.ifhightrisk.value(), 2),
            "medium_risk": round(self.ui.ifmediumrisk.value(), 2),
        }
        self.settings.save(data)
        QMessageBox.information(self, "Успех", "Настройки сохранены")

    def reset_settings_to_default(self):
        self.settings.reset()
        self.load_settings_to_ui()
        QMessageBox.information(
            self, "Сброс", "Установлены настройки по умолчанию"
        )


    def logout(self):
        reply = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы действительно хотите выйти из аккаунта?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            from login_window import LoginWindow
            self.login_window = LoginWindow()
            self.login_window.show()
            
            # Закрываем текущее окно
            self.close()

    def open_chat(self):
        if self.chat_window is None:
            self.chat_window = UiChat()

            x = self.geometry().right() + 10
            y = self.y()  # ← верхний край всего окна (с заголовком)
        
            self.chat_window.move(x, y)

        self.chat_window.show()
        self.chat_window.raise_()
        self.chat_window.activateWindow()



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AdminWindow()
    window.show()
    sys.exit(app.exec())


    