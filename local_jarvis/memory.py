"""Explicitly enabled local memory; disabled mode creates no files."""
import sqlite3
from contextlib import closing

class Memory:
    def __init__(self, path, enabled=False):
        self.path = path
        self.enabled = enabled
        if enabled:
            with closing(sqlite3.connect(path)) as db, db:
                db.execute("CREATE TABLE IF NOT EXISTS memory (id INTEGER PRIMARY KEY, note TEXT NOT NULL)")

    def add(self, note):
        if not self.enabled:
            return False
        if not isinstance(note, str) or not note.strip() or len(note) > 4096:
            raise ValueError("Invalid note")
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO memory(note) VALUES (?)", (note,))
        return True

    def recent(self, limit=20):
        if not self.enabled:
            return []
        if not isinstance(limit, int) or not 1 <= limit <= 100:
            raise ValueError("Invalid limit")
        with closing(sqlite3.connect(self.path)) as db:
            return [row[0] for row in db.execute("SELECT note FROM memory ORDER BY id DESC LIMIT ?", (limit,))]

    def clear(self):
        if self.enabled:
            with closing(sqlite3.connect(self.path)) as db, db:
                db.execute("DELETE FROM memory")
