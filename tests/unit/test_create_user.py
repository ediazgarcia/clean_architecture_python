# tests/unit/test_create_user.py

import pytest
from src.core.usecases.create_user import CreateUserUseCase
from src.infrastructure.repositories.sqlite_user_repository import SQLiteUserRepository

@pytest.fixture
def user_repo():
    """Fixture que crea un repositorio SQLite en memoria para pruebas."""
    return SQLiteUserRepository(":memory:")

def test_create_user_success(user_repo):
    """Prueba que se puede crear un usuario válido."""
    use_case = CreateUserUseCase(user_repo)

    user = use_case.execute("Juan", "juan@example.com")

    assert user.name == "Juan"
    assert user.email == "juan@example.com"
    assert user.id is not None

def test_create_user_invalid(user_repo):
    """Prueba que falla con datos inválidos."""
    use_case = CreateUserUseCase(user_repo)

    with pytest.raises(ValueError):
        use_case.execute("", "juan@example.com")