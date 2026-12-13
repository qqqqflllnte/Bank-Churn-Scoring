from Ui.admin_ui import Ui_admin_window
from transactions_window import TransactionsWindow
from ai_assistant import AIAssistant
from ai_chat import UiChat
from adduser_window import AddUserDialog
from setting_manager import SettingManager
from calculate_churn import ChurnScorer
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtCore import QDate
from PySide6.QtWidgets import QMainWindow, QDialog, QMessageBox, QApplication, QFileDialog, QTableWidgetItem, QHeaderView, QAbstractItemView
import sqlite3
import pandas as pd
from database import Data
import sys, os



class AdminWindow(QMainWindow):
    def __init__(self, username="admin", role="admin"):
        super().__init__()
        self.ui = Ui_admin_window()
        self.ui.setupUi(self)
        self.settings = SettingManager()
        self.db = Data()
        self.scorer = ChurnScorer()
        self.ai_assistant = AIAssistant()
        self.current_user = username
        self.current_role = role

        self.setWindowTitle(f"Скоринг оттока клиентов банка - {self.current_user} ({self.current_role})")
        self.update_history_table()
        self.update_users_table()
        self.load_settings_to_ui()
        self.auto_load_if_data_exists()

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
        self.ui.transactionbtn.clicked.connect(self.open_transactions)
        self.ui.applybtn_2.clicked.connect(self.apply_filters)
        self.ui.resetbtn_2.clicked.connect(self.reset_filters)
        self.ui.customerstable.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ui.customerstable.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.ui.customerstable.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.ui.exportbtn.clicked.connect(self.export_to_excel)
        self.ui.exportbtn_2.clicked.connect(self.export_full_to_excel)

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


        
    def showEvent(self, event):
        super().showEvent(event)
        if not hasattr(self, '_centered'):
            self._center_window(offset_x=-200)
            self._centered = True
    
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
       self.update_otchet_table()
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

    def update_otchet_table(self):
        logs = self.db.get_full_otchet()

        table = self.ui.fullotchetable

        table.setRowCount(len(logs))
        table.setColumnCount(3)
        table.setHorizontalHeaderLabels(
            ["Риск", "Кол-во", "Общая сумма"]
        )
        for row_idx, (risk, count, total_sum) in enumerate(logs):
            table.setItem(row_idx, 0, QTableWidgetItem(str(risk)))
            table.setItem(row_idx, 1, QTableWidgetItem(str(count)))
            table.setItem(row_idx, 2, QTableWidgetItem(str(total_sum)))

        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.setSelectionBehavior(QAbstractItemView.SelectRows)
        table.verticalHeader().setVisible(False)
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        table.setFocusPolicy(Qt.FocusPolicy.NoFocus)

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


    def open_transactions(self):
        selected_row = self.ui.customerstable.currentRow()
        if selected_row == -1:
            QMessageBox.warning(self, "Внимание", "Выберите клиента из таблицы")
            return
        customer_id = self.ui.customerstable.item(selected_row, 0).text()
        customer_name = self.ui.customerstable.item(selected_row, 1).text() 
        
        self.transactions_window = TransactionsWindow(customer_id, customer_name)
        self.transactions_window.show()


    def export_to_excel(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Сохранить отчёт по клиентам", "clients_otchet.xlsx", "Excel files (*.xlsx)"
        )
        if not file_path:
            return 
        try:
            conn = sqlite3.connect("db/churn.db")
            query = "SELECT * FROM clients" 
            df = pd.read_sql_query(query, conn)
            conn.close()

            df = df.rename(columns={
                "customer_id": "ID клиента",
                "name": "Имя",
                "risk": "Риск",
                "churn_score": "Балл оттока",
                "frequency": "Частота",
                "periodicity": "Темп",
                "regularity": "Регулярность",
                "transaction_count": "Транзакции",
                "total_amount": "Общая сумма",
                "avg_amount": "Средняя сумма",
                "last_activity": "Последняя активность"
            })

            def color_risk(row):
                if row['Риск'] == 'Высокий':
                    return ['background-color: #F8D7DA'] * len(row)
                elif row['Риск'] == 'Средний':
                    return ['background-color: #FFF3CD'] * len(row)
                elif row['Риск'] == 'Низкий':
                    return ['background-color: #D4EDDA'] * len(row)
                return [''] * len(row)
            styled_df = df.style.apply(color_risk, axis=1)
            styled_df.to_excel(file_path, index=False, sheet_name="Клиенты", engine='openpyxl')
            QMessageBox.information(self, "Успех", f"Отчёт успешно сохранён в:\n{file_path}")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить файл")

    def export_full_to_excel(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Сохранить отчёт", "otchet.xlsx", "Excel files (*.xlsx)"
        )
        if not file_path:
            return 
        try:
            conn = sqlite3.connect("db/churn.db")
            query = "SELECT risk, COUNT(*) as count, SUM(total_amount) as total_sum FROM clients GROUP BY risk"
            df = pd.read_sql_query(query, conn)
            conn.close()

            df = df.rename(columns={
                "risk": "Риск",
                "count": "Кол-во",
                "total_sum": "Общая сумма",
            })
            df.to_excel(file_path, index=False, sheet_name="Клиенты")
            QMessageBox.information(self, "Успех", f"Отчёт успешно сохранён в:\n{file_path}")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить файл")


    def auto_load_if_data_exists(self):
        rows = self.scorer.calculate_churn_table()
        if rows:
            self.update_scoring_table(rows)
            self.update_otchet_table()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AdminWindow()
    window.show()
    sys.exit(app.exec())


    