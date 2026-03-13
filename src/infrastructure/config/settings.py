# infrastructure/config/settings.py

import os

class Settings:
    """
    Configuraciones de la aplicación.

    Carga variables de entorno.
    """

    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///app.db')