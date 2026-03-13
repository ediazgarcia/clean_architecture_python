# core/repositories/user_repository.py

from abc import ABC, abstractmethod
from typing import List, Optional
from ..entities.user import User

class UserRepository(ABC):
    """
    Interfaz para el repositorio de usuarios.

    Define las operaciones de acceso a datos para usuarios.
    Las implementaciones estarán en la capa de infraestructura.
    """

    @abstractmethod
    def get_by_id(self, user_id: int) -> Optional[User]:
        """Obtiene un usuario por ID."""
        pass

    @abstractmethod
    def get_all(self) -> List[User]:
        """Obtiene todos los usuarios."""
        pass

    @abstractmethod
    def save(self, user: User) -> User:
        """Guarda un usuario."""
        pass

    @abstractmethod
    def delete(self, user_id: int) -> bool:
        """Elimina un usuario por ID."""
        pass