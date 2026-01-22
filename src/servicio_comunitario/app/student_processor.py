from servicio_comunitario.infrastructure.gmail.gmail_authenticator import (
    GmailAuthenticator,
)
from servicio_comunitario.config import auth
from servicio_comunitario.infrastructure.gmail.auth_factory import AuthFactory
from servicio_comunitario.infrastructure.gmail.gmail_reader import GmailEmailReader
from servicio_comunitario.infrastructure.excel.student_repository import StudentService
from servicio_comunitario.domain.models import Student
from servicio_comunitario.utils.email import extract_email
from servicio_comunitario.paths import Paths
from loguru import logger


class GmailBotFacade:
    def __init__(self, paths: Paths):
        # Encapsulamos la complejidad de inicialización
        self.paths: Paths = paths
        self.student_service: StudentService = StudentService()
        self.authenticator: GmailAuthenticator = AuthFactory.create(paths.AUTH_PATH)
        self.email_reader: GmailEmailReader

    def _initialize_email_service(self) -> bool:
        if self.authenticator.authenticate():
            self.email_reader = GmailEmailReader(self.authenticator)
            return True
        return False

    def process_student_attachments(self, max_emails: int = 10):
        """Método de fachada que simplifica todo el proceso."""

        # 1. Obtener base de datos de estudiantes
        students = self.student_service.get_all_students(self.paths.INPUT_DIR)
        all_emails: dict[str, Student] = {s.email: s for s in students}
        logger.info(f"Base de datos cargada: {len(students)} estudiantes.")

        # 2. Preparar conexión
        if not self._initialize_email_service():
            logger.error("Error de autenticación en Gmail.")
            return

        # 3. Procesar correos
        unread_emails = self.email_reader.get_unread_emails(max_results=max_emails)

        for email in unread_emails:
            sender_email = extract_email(email.sender)
            student: None | Student = all_emails.get(sender_email)

            if student:
                logger.info(
                    f"Procesando entrega de: {student.first_name} {student.last_name} ({sender_email})"
                )
                student_path = (
                    self.paths.INPUT_DIR
                    / f"{student.id}-{student.last_name} {student.first_name}"
                )
                email.downloadAllAttachments(student_path)

            else:
                logger.warning(
                    f"Correo no reconocido: {sender_email}. Marcado como leido. Omitiendo..."
                )
            email.markAsRead()
