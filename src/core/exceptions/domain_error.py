# core/exceptions/domain_error.py

class DomainError(Exception):
    """
    Excepción base para errores del dominio.

    Todas las excepciones de negocio deben heredar de esta.
    """
    pass