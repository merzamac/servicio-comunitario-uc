import ezgmail
import pickle
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from servicio_comunitario.patterns.interfaces import IAuthenticator
from typing import Optional
from servicio_comunitario.patterns.token_io import TokenIO


class GmailAuthenticator(IAuthenticator):
    def __init__(self, credentials_path: Path, token_path: Path = Path("token.json")):
        self.credentials_path = credentials_path
        self.token_path = token_path

    def authenticate(self) -> bool:
        """Autentica con Gmail API usando el flujo OAuth2"""

        # Inicializar ezgmail con las credenciales
        ezgmail.init(
            credentialsFile=str(self.credentials_path), tokenFile=str(self.token_path)
        )
        return ezgmail.LOGGED_IN

    @property
    def is_authenticated(self) -> bool:
        return hasattr(ezgmail, "EMAIL_ADDRESS") and ezgmail.EMAIL_ADDRESS

    def revoke_authentication(self):
        """Revoca la autenticación eliminando el token"""
        if self.token_path.exists():
            self.token_path.unlink()
        # ezgmail no tiene método para limpiar estado interno
        # Podrías necesitar reiniciar el proceso
