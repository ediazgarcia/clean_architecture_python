# infrastructure/repositories/sqlite_user_repository.py

import sqlite3
from typing import List, Optional
from ...core.entities.user import User
from ...core.repositories.user_repository import UserRepository

class SQLiteUserRepository(UserRepository):
    """
    Implementación del repositorio de usuarios usando SQLite.

    Para persistencia real. Crea la tabla si no existe.
    """

    def __init__(self, db_path: str = ":memory:"):
        self.db_path = db_path
        if db_path == ":memory:":
            # Para pruebas, usar conexión persistente
            self.conn = sqlite3.connect(db_path)
            self._create_table()
        else:
            # Para archivos reales, crear tabla en cada conexión
            self.conn = None
            with sqlite3.connect(db_path) as conn:
                self._create_table()

    def _get_conn(self):
        if self.conn:
            return self.conn
        return sqlite3.connect(self.db_path)

    def _create_table(self):
        """Crea la tabla de usuarios si no existe."""
        conn = self._get_conn()
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)
        if not self.conn:
            conn.commit()
            conn.close()

    def get_by_id(self, user_id: int) -> Optional[User]:
        conn = self._get_conn()
        try:
            cursor = conn.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
            row = cursor.fetchone()
            if row:
                return User(id=row[0], name=row[1], email=row[2])
        finally:
            if not self.conn:
                conn.close()
        return None

    def get_all(self) -> List[User]:
        conn = self._get_conn()
        try:
            cursor = conn.execute("SELECT id, name, email FROM users")
            rows = cursor.fetchall()
            return [User(id=row[0], name=row[1], email=row[2]) for row in rows]
        finally:
            if not self.conn:
                conn.close()

    def save(self, user: User) -> User:
        conn = self._get_conn()
        try:
            if user.id is None:
                cursor = conn.execute("INSERT INTO users (name, email) VALUES (?, ?)", (user.name, user.email))
                user.id = cursor.lastrowid
            else:
                conn.execute("UPDATE users SET name = ?, email = ? WHERE id = ?", (user.name, user.email, user.id))
            conn.commit()
        finally:
            if not self.conn:
                conn.close()
        return user

    def delete(self, user_id: int) -> bool:
        conn = self._get_conn()
        try:
            cursor = conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            if not self.conn:
                conn.close()