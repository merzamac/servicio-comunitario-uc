from typing import Optional
from servicio_comunitario.infrastructure.gmail.gmail_authenticator import (
    GmailAuthenticator,
)
from pathlib import Path
from servicio_comunitario.exceptions.app import CredentialFileNotFoundException


class AuthFactory:
    """
    Factory simple para crear autenticadores solo organiza la creación
    """

    @staticmethod
    def create(auth_path: Path) -> GmailAuthenticator:
        """Crea autenticador con ruta absoluta"""

        files_json: dict[str, Path] = {
            file.stem: file for file in tuple(auth_path.glob("*.json"))
        }
        credential: Path | None = files_json.get("credentials")
        token: Path | None = files_json.get("token")

        if not credential:
            raise CredentialFileNotFoundException()

        if not token:
            token = files_json["credentials"].parent / "token.json"

        return GmailAuthenticator(credential, token)
