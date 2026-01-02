import sqlite3

def get_connection():
    conn = sqlite3.connect("loan.db")
    return conn

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS loan_applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            salary INTEGER,
            credit_score INTEGER,
            employment_status TEXT,
            result TEXT
        )
    """)

    conn.commit()
    conn.close()
