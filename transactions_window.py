from PySide6.QtWidgets import QDialog, QTableWidgetItem, QAbstractItemView, QHeaderView
from PySide6.QtCore import Qt
import sqlite3
from Ui.transactions import Ui_Dialog  # твой UI из Designer

DB_PATH = "db/churn.db"

class TransactionsWindow(QDialog):
    def __init__(self, customer_id: str, customer_name: str = ""):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.setWindowTitle(f"Транзакции клиента {customer_id} — {customer_name}")
        
        self.ui.tableWidget.setColumnCount(4)
        self.ui.tableWidget.setHorizontalHeaderLabels(["Дата", "Сумма", "Тип", "Референс"])
        self.ui.tableWidget.verticalHeader().setVisible(False)
        self.ui.tableWidget.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ui.tableWidget.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.ui.tableWidget.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.ui.tableWidget.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.load_transactions()
    
    def load_transactions(self):
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()
        cur.execute("""
            SELECT txn_date, amount, txn_type, txn_ref
            FROM transactions 
            WHERE customer_id = ?
            ORDER BY txn_date DESC
        """, (self.customer_id,))
        rows = cur.fetchall()
        conn.close()
        self.ui.tableWidget.setRowCount(0)
        for row in rows:
            row_position = self.ui.tableWidget.rowCount()
            self.ui.tableWidget.insertRow(row_position)
            
            self.ui.tableWidget.setItem(row_position, 0, QTableWidgetItem(str(row["txn_date"])))
            self.ui.tableWidget.setItem(row_position, 1, QTableWidgetItem(f"{row['amount']:.2f}"))
            self.ui.tableWidget.setItem(row_position, 2, QTableWidgetItem(str(row["txn_type"])))
            self.ui.tableWidget.setItem(row_position, 3, QTableWidgetItem(str(row["txn_ref"])))