# infrastructure/repositories/in_memory_user_repository.py

from typing import List, Optional, Dict
from ...core.entities.user import User
from ...core.repositories.user_repository import UserRepository

class InMemoryUserRepository(UserRepository):
    """
    Implementación en memoria del repositorio de usuarios.

    Para desarrollo y pruebas. En producción usarías una base de datos.
    """

    def __init__(self):
        self.users: Dict[int, User] = {}
        self.next_id = 1

    def get_by_id(self, user_id: int) -> Optional[User]:
        return self.users.get(user_id)

    def get_all(self) -> List[User]:
        return list(self.users.values())

    def save(self, user: User) -> User:
        if user.id is None:
            user.id = self.next_id
            self.next_id += 1
        self.users[user.id] = user
        return user

    def delete(self, user_id: int) -> bool:
        if user_id in self.users:
            del self.users[user_id]
            return True
        return False