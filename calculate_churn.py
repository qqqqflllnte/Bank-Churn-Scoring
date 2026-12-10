from datetime import datetime
import sqlite3
from setting_manager import SettingManager


class ChurnScorer:
    def __init__(self, db_path="db/churn.db"):
        self.db_path = db_path
        self.settings_mgr = SettingManager()
        self._init_clients_table()


    def _init_clients_table(self):
        conn = sqlite3.connect(self.db_path)
        conn.execute("""CREATE TABLE IF NOT EXISTS clients (
            customer_id TEXT PRIMARY KEY, name TEXT, risk TEXT,
            churn_score REAL, frequency REAL, periodicity REAL,
            regularity REAL, transaction_count INTEGER,
            total_amount REAL, avg_amount REAL, last_activity TEXT
        )""")
        conn.commit()
        conn.close()

    def _save_to_db(self, rows):
        conn = sqlite3.connect(self.db_path)
        conn.execute("DELETE FROM clients") 
        conn.executemany(
            "INSERT INTO clients VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", 
            rows
        )
        conn.commit()
        conn.close()

    def calculate_churn_table(self, filters=None, save_to_db=True):
        cfg = self.settings_mgr.load_settings()

        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        cur.execute("""
            SELECT customer_id, name, COUNT(*), SUM(amount), AVG(amount), MIN(txn_date), MAX(txn_date)
            FROM transactions
            GROUP BY customer_id, name
        """)
        rows = cur.fetchall()
        conn.close()

        if not rows:
            return []

        all_first = min(r[5] for r in rows)
        all_last = max(r[6] for r in rows)
        report_days = (
            datetime.strptime(all_last, "%Y-%m-%d") - datetime.strptime(all_first, "%Y-%m-%d")
        ).days + 1
        report_days = max(report_days, 1)

        months = max(report_days / 30.0, 1.0)
        target_total = cfg["target_txns"] * months
        result = []
        for cust_id, name, cnt, total, avg, first_d, last_d in rows:
            freq = min(cnt / target_total, 1.0)
            days_span = (
                datetime.strptime(last_d, "%Y-%m-%d")
                - datetime.strptime(first_d, "%Y-%m-%d")
            ).days + 1
            period = min(days_span / report_days, 1.0)
            expected_rate = cfg["target_txns"] / 30.0 
            actual_rate = cnt / days_span
            reg = min(actual_rate / expected_rate, 1.0) if cnt > 1 else 0.0
            w_sum = cfg["frequency"] + cfg["periodicity"] + cfg["regularity"]
            activity = (
                (
                    freq * cfg["frequency"]
                    + period * cfg["periodicity"]
                    + reg * cfg["regularity"]
                ) 
            / w_sum
            if w_sum > 0
            else 0.0
            )
            score = round(max(0.0, min(100.0, (1.0 - activity) * 100)), 1)
            risk = (
                "Высокий"
                if score >= cfg["high_risk"]
                else ("Средний" if score >= cfg["medium_risk"] else "Низкий")
            )

            if filters:
                if risk not in filters["risks"]:
                    continue

                q = filters["search"].lower()
                if q and (q not in cust_id.lower() and q not in name.lower()):
                    continue

                if (
                    filters["min_amount"] is not None
                    and total < filters["min_amount"]
                ):
                    continue
                if (
                    filters["max_amount"] is not None
                    and total > filters["max_amount"]
                ):
                    continue

                if filters["use_dates"]:
                    if not (
                        filters["date_from"] <= last_d <= filters["date_to"]
                    ):
                        continue
            result.append([
                cust_id,
                name,
                risk,
                f"{score:.1f}",
                f"{freq:.3f}",
                f"{period:.3f}",
                f"{reg:.3f}",
                str(cnt),
                f"{total:,.2f}",
                f"{avg:,.2f}",
                last_d,
            ])
        result.sort(key=lambda r: float(r[3]), reverse=True)
        if save_to_db:
            self._save_to_db(result)
        return result
