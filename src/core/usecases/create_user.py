# core/usecases/create_user.py

from ..entities.user import User
from ..repositories.user_repository import UserRepository

class CreateUserUseCase:
    """
    Caso de uso para crear un usuario.

    Contiene la lógica de negocio para crear usuarios.
    """

    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, name: str, email: str) -> User:
        """
        Ejecuta el caso de uso.

        Args:
            name: Nombre del usuario.
            email: Email del usuario.

        Returns:
            El usuario creado.

        Raises:
            ValueError: Si los datos son inválidos.
        """
        user = User(name=name, email=email)
        if not user.is_valid():
            raise ValueError("Datos de usuario inválidos")
        return self.user_repository.save(user)