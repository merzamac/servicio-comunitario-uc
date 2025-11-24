from servicio_comunitario.authentication.gmail_authenticator import GmailAuthenticator
import time
from servicio_comunitario.config import credential, token, auth
from servicio_comunitario.gmail.auth_factory import AuthFactory
from servicio_comunitario.gmail.gmail_reader import GmailEmailReader


def main():
    # 1. Crear autenticador (puedes cambiar la ruta fácilmente)
    authenticator:GmailAuthenticator = AuthFactory.create(auth)

    # 2. Autenticar
    if not authenticator.authenticate():
        print(" Authentication failed. Exiting.")
        return

    # 3. Crear lector de emails
    email_reader = GmailEmailReader(authenticator)

    # 4. Bucle principal
    for email in email_reader.get_unread_emails(max_results=10):
        print(f"   • {email.sender}: {email.subject}")


if __name__ == "__main__":
    main()
