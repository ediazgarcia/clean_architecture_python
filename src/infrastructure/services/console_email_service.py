# infrastructure/services/console_email_service.py

class ConsoleEmailService:
    """
    Servicio de email que imprime en consola.

    Para desarrollo. En producción usarías un servicio real como SendGrid.
    """

    def send_email(self, to: str, subject: str, body: str):
        """
        Envía un email (simulado en consola).

        Args:
            to: Destinatario.
            subject: Asunto.
            body: Cuerpo del mensaje.
        """
        print(f"Enviando email a {to}: {subject}\n{body}")