from PySide6 import QtWidgets, QtSql
from PySide6.QtWidgets import QFileDialog
import csv
from datetime import datetime
from adduser_window import AddUserDialog

class Data:
    def __init__(self):
        super(Data, self).__init__()
        self.create_connection()
        self.adduser = AddUserDialog()

    def create_connection(self):
        db = QtSql.QSqlDatabase.addDatabase('QSQLITE')
        db.setDatabaseName("db/churn.db")

        if not db.open():
            QtWidgets.QMessageBox.critical(None, "Не получилось открыть базу данных.",
                                           "Нажмите Отмена, чтобы выйти.", QtWidgets.QMessageBox.Cancel)

            return False

        query = QtSql.QSqlQuery()
        query.exec(
            "CREATE TABLE IF NOT EXISTS transactions (txn_ref TEXT PRIMARY KEY, customer_id TEXT, name TEXT, txn_date DATE, amount REAL, txn_type TEXT)"
            )
        query.exec(
            "CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE, password TEXT NOT NULL, role TEXT NOT NULL, status TEXT DEFAULT 'Active', date DATE)"
            )
        query.exec(
            "CREATE TABLE IF NOT EXISTS upload_history (id INTEGER PRIMARY KEY AUTOINCREMENT, upload_date TEXT, file_name TEXT, username TEXT)"
            )

        return True

    def load_csv(self, file_path):
        query = QtSql.QSqlQuery()

        with open(file_path, encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                
                query.exec(
                    f"INSERT OR IGNORE INTO transactions VALUES ('{row['txn_ref']}', '{row['customer_id']}', '{row['name']}', '{row['txn_date']}', {row['amount']}, '{row['txn_type']}')"
                )

#история загрузок
    def add_upload_log(self, file_name, username):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        query = QtSql.QSqlQuery()
        query.exec(
            f"INSERT INTO upload_history (upload_date, file_name, username) VALUES ('{now}', '{file_name}', '{username}')"
        )

    def get_upload_logs_history(self):
        query = QtSql.QSqlQuery(
            "SELECT upload_date, file_name, username FROM upload_history ORDER BY id DESC"
        )
        logs = []

        while query.next():
            logs.append((query.value(0), query.value(1), query.value(2)))
        return logs

    def delete_history(self):
        query = QtSql.QSqlQuery()
        query.exec(
            "DELETE FROM upload_history"
        )

    def clear_data(self):
        query = QtSql.QSqlQuery()
        query.exec(
            "DELETE FROM transactions"
        )
    

#таблица пользователей
    def add_user(self, username, password, role):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        query = QtSql.QSqlQuery()
        query.exec(
            f"INSERT INTO users (username, password, role, date) VALUES ('{username}', '{password}', '{role}', '{now}')"
        )

    def get_users(self):
        query = QtSql.QSqlQuery(
            "SELECT username, role, status, date from users ORDER BY user_id DESC"
        )
        logs = []
        while query.next():
            logs.append((query.value(0), query.value(1), query.value(2), query.value(3)))
        return logs

    def delete_user(self, username):
        query = QtSql.QSqlQuery()
        query.exec(f"DELETE FROM users WHERE username = '{username}'")

#итоговый отчёт
    def get_full_otchet(self):
        query = QtSql.QSqlQuery(
            "SELECT risk, COUNT(*) as count, SUM(total_amount) as total_sum FROM clients GROUP BY risk"
        )
        logs = []
        while query.next():
            logs.append((query.value(0), query.value(1), query.value(2)))
        return logs