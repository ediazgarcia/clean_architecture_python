# presentation/api/user_controller.py

from fastapi import APIRouter, HTTPException
from ...application.services.user_service import UserService
from ...infrastructure.repositories.sqlite_user_repository import SQLiteUserRepository

router = APIRouter()

# Configuración simple (en producción usar DI framework)
user_repo = SQLiteUserRepository("users.db")  # Base de datos persistente
user_service = UserService(user_repo)

@router.post("/users")
def create_user(name: str, email: str):
    """
    Crea un nuevo usuario.

    Args:
        name: Nombre del usuario.
        email: Email del usuario.

    Returns:
        El usuario creado.
    """
    try:
        user = user_service.create_user(name, email)
        return {"id": user.id, "name": user.name, "email": user.email}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))