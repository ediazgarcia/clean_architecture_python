# application/dtos/user_dto.py

from typing import Optional
from dataclasses import dataclass

@dataclass
class UserDTO:
    """
    DTO para transferir datos de usuario.

    Usado para comunicación entre capas.
    """
    id: Optional[int]
    name: str
    email: str