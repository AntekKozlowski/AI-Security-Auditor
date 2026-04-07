"""
Database Management Module.
Handles secure, persistent storage of audit logs using a local SQLite database.
"""

import sqlite3
from datetime import datetime

# Constant defining the local SQLite database file name
DB_NAME = "audit_logs.db"


def init_db():
    """
    Initializes the SQLite database and creates the necessary schema.
    Ensures that the 'audit_results' table exists before any data insertion.
    """
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        # Create the main table for storing audit logs if it doesn't already exist
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS audit_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_name TEXT,
                timestamp TEXT,
                vulnerability_type TEXT,
                severity TEXT,
                explanation TEXT,
                is_vulnerable BOOLEAN
            )
        ''')
        conn.commit()


def save_audit_result(file_path: str, report):
    """
    Saves a single AI security audit result to the database.

    This function uses strict SQL parameterization (the '?' placeholders)
    to securely bind variables, effectively preventing SQL Injection attacks.

    Args:
        file_path (str): The path of the file that was analyzed.
        report (VulnerabilityReport): The parsed Pydantic object containing the AI's findings.
    """
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()

        # Parameterized SQL query to safely insert data
        query = '''
            INSERT INTO audit_results (
                file_name, timestamp, vulnerability_type, severity, explanation, is_vulnerable
            )
            VALUES (?, ?, ?, ?, ?, ?)
        '''

        # Execute the query, binding the report data to the placeholders
        cursor.execute(query, (
            str(file_path),
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            report.vulnerability_type,
            report.severity,
            report.explanation,
            report.is_vulnerable
        ))
        conn.commit()


# Automatically initialize the database and ensure schema exists when the module is imported
init_db()