# infrastructure/repositories/__init__.py
from .in_memory_user_repository import InMemoryUserRepository
from .sqlite_user_repository import SQLiteUserRepository

__all__ = ['InMemoryUserRepository', 'SQLiteUserRepository']