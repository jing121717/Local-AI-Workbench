import sqlite3
from pathlib import Path


class LocalCache:
    def __init__(self, db_path: str = "gui_cache/gui_cache.db") -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.db_path)
        self._create_tables()

    def _create_tables(self) -> None:
        cursor = self.conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id INTEGER,
                role TEXT,
                content TEXT
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                content TEXT
            )
            """
        )
        self.conn.commit()

    def set_setting(self, key: str, value: str) -> None:
        self.conn.execute("REPLACE INTO settings(key, value) VALUES(?, ?)", (key, value))
        self.conn.commit()

    def get_setting(self, key: str, default: str = "") -> str:
        cursor = self.conn.execute("SELECT value FROM settings WHERE key = ?", (key,))
        row = cursor.fetchone()
        return row[0] if row else default

    def save_message(self, session_id: int, role: str, content: str) -> None:
        self.conn.execute(
            "INSERT INTO messages(session_id, role, content) VALUES(?, ?, ?)",
            (session_id, role, content),
        )
        self.conn.commit()

    def list_messages(self, session_id: int) -> list[tuple]:
        cursor = self.conn.execute(
            "SELECT role, content FROM messages WHERE session_id = ? ORDER BY id ASC",
            (session_id,),
        )
        return cursor.fetchall()

    def cache_document(self, title: str, content: str) -> None:
        self.conn.execute("INSERT INTO documents(title, content) VALUES(?, ?)", (title, content))
        self.conn.commit()

    def list_documents(self) -> list[tuple]:
        cursor = self.conn.execute("SELECT title, content FROM documents ORDER BY id DESC")
        return cursor.fetchall()
