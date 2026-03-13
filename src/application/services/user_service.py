# application/services/user_service.py

from ...core.usecases.create_user import CreateUserUseCase
from ...core.repositories.user_repository import UserRepository

class UserService:
    """
    Servicio de aplicación para usuarios.

    Coordina los casos de uso y maneja transacciones si es necesario.
    """

    def __init__(self, user_repository: UserRepository):
        self.create_user_use_case = CreateUserUseCase(user_repository)

    def create_user(self, name: str, email: str):
        """
        Crea un nuevo usuario.

        Args:
            name: Nombre del usuario.
            email: Email del usuario.

        Returns:
            El usuario creado.
        """
        return self.create_user_use_case.execute(name, email)