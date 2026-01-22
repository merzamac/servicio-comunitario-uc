import ezgmail
from servicio_comunitario.infrastructure.interfaces import IEmailReader
from servicio_comunitario.infrastructure.gmail.gmail_authenticator import (
    GmailAuthenticator,
)


class GmailEmailReader(IEmailReader):
    """
    Lector de emails simple y reutilizable
    Puede tener múltiples instancias
    """

    def __init__(self, authenticator: GmailAuthenticator):
        self._authenticator = authenticator

    def get_unread_emails(self, max_results: int = 50):
        """Obtiene emails no leídos"""
        # Verificar autenticación primero
        if not self._authenticator.is_authenticated:
            print("Not authenticated, attempting to authenticate...")
            if not self._authenticator.authenticate():
                print("Cannot read emails without authentication")
                return []

        for thread in ezgmail.unread(maxResults=max_results):
            yield thread.messages.pop()

    def _extract_sender_info(self, sender_string: str) -> dict:
        """Extrae información del remitente"""
        if "<" in sender_string:
            name = sender_string.split("<")[0].strip().strip('"')
            email = sender_string.split("<")[1].rstrip(">")
        else:
            name = sender_string
            email = sender_string

        return {"name": name, "email": email}
