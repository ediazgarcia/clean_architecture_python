# presentation/cli/main.py

import click
from ...application.services.user_service import UserService
from ...infrastructure.repositories.sqlite_user_repository import SQLiteUserRepository

@click.group()
def main():
    """CLI para la aplicación."""
    pass

@main.command()
@click.option('--name', required=True, help='Nombre del usuario')
@click.option('--email', required=True, help='Email del usuario')
def create_user(name, email):
    """Crea un nuevo usuario."""
    user_repo = SQLiteUserRepository("users.db")
    user_service = UserService(user_repo)
    try:
        user = user_service.create_user(name, email)
        click.echo(f"Usuario creado: {user.name} ({user.email})")
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)

if __name__ == '__main__':
    main()