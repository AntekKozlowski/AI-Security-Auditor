import sqlite3
from datetime import datetime

DB_NAME = "audit_logs.db"


def setup_database():
    """Initializes the SQLite database for storing security audit logs."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS audits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            file_name TEXT NOT NULL,
            is_vulnerable BOOLEAN NOT NULL,
            vulnerability_type TEXT,
            severity TEXT
        )
    ''')

    conn.commit()
    conn.close()


def log_audit(file_name: str, is_vulnerable: bool, vuln_type: str, severity: str):
    """Saves the result of a security audit into the database."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute('''
        INSERT INTO audits (timestamp, file_name, is_vulnerable, vulnerability_type, severity)
        VALUES (?, ?, ?, ?, ?)
    ''', (now, file_name, is_vulnerable, vuln_type, severity))

    conn.commit()
    conn.close()