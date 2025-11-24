from typing import Optional
from servicio_comunitario.authentication.gmail_authenticator import GmailAuthenticator
from pathlib import Path
import os


class AuthFactory:
    """
    Factory simple para crear autenticadores solo organiza la creación
    """

    @staticmethod
    def create(auth_path: Path) -> GmailAuthenticator:
        """Crea autenticador con ruta absoluta"""

        files_json = {file.stem: file for file in tuple(auth_path.glob("*.json"))}
        credential = files_json.get("credentials")
        token = files_json.get("token")

        if not credential:
            raise ValueError(
                "The credentials file must exist: auth/credentials.json no found"
            )
        if not token:
            token = files_json["credentials"].parent / "token.json"

        return GmailAuthenticator(credential, token)
