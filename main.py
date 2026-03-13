# main.py

"""
Punto de entrada principal de la aplicación.

Aquí se configura la inyección de dependencias y se inicia la aplicación.
"""

from src.infrastructure.repositories.sqlite_user_repository import SQLiteUserRepository
from src.application.services.user_service import UserService

# Configurar dependencias
user_repo = SQLiteUserRepository("users.db")  # Base de datos persistente
user_service = UserService(user_repo)

# Aquí podrías iniciar FastAPI, Flask, etc.
# Por ejemplo:
# from src.presentation.api.user_controller import router
# app = FastAPI()
# app.include_router(router)

if __name__ == "__main__":
    print("Aplicación iniciada con SQLite. Ejecuta 'python -m src.presentation.cli.main' para CLI.")