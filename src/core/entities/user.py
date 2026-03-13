# core/entities/user.py

from typing import Optional
from dataclasses import dataclass

@dataclass
class User:
    """
    Entidad User: representa un usuario en el sistema.

    Esta es una entidad de dominio puro, sin dependencias externas.
    """
    id: Optional[int] = None
    name: str = ""
    email: str = ""

    def is_valid(self) -> bool:
        """Valida si el usuario tiene datos básicos."""
        return bool(self.name and self.email)