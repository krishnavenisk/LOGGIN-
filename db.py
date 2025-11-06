import sqlite3
from datetime import datetime

class Database:
    def __init__(self, db_name="data.db"):
        self.db_name = db_name
        self.create_tables()

    def connect(self):
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        conn = self.connect()
        cur = conn.cursor()

        cur.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            role TEXT,
            created_at TEXT
        )''')

        cur.execute('''CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            contact TEXT,
            email TEXT,
            address TEXT,
            created_at TEXT
        )''')

        cur.execute('''CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id INTEGER,
            project_name TEXT,
            status TEXT,
            budget REAL,
            start_date TEXT,
            end_date TEXT,
            FOREIGN KEY (client_id) REFERENCES clients(id)
        )''')

        cur.execute('''CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER,
            file_name TEXT,
            upload_date TEXT,
            FOREIGN KEY (project_id) REFERENCES projects(id)
        )''')

        # Add default admin if not exists
        cur.execute("SELECT * FROM users WHERE username = ?", ("admin",))
        if not cur.fetchone():
            cur.execute(
                "INSERT INTO users (username, password, role, created_at) VALUES (?, ?, ?, ?)",
                ("admin", "admin123", "admin", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
            )

        conn.commit()
        conn.close()

    def fetch_users(self):
        conn = self.connect()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users")
        data = cur.fetchall()
        conn.close()
        return data
