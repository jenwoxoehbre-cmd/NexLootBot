
import sqlite3

DB_NAME = "nexloot.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                telegram_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                balance INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def add_user(telegram_id, username=None, first_name=None):
    with get_connection() as conn:
        conn.execute("""
            INSERT OR IGNORE INTO users
            (telegram_id, username, first_name)
            VALUES (?, ?, ?)
        """, (telegram_id, username, first_name))


def get_user(telegram_id):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            SELECT telegram_id, username, first_name, balance
            FROM users
            WHERE telegram_id = ?
            """,
            (telegram_id,)
        )
        return cursor.f
      etchone()
