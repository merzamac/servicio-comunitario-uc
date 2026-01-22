from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from servicio_comunitario.domain.models import Student
from polars import DataFrame


class IAuthenticator(ABC):
    @abstractmethod
    def authenticate(self) -> bool:
        pass

    @property
    @abstractmethod
    def is_authenticated(self) -> bool:
        pass


class ICredentialsProvider(ABC):
    @abstractmethod
    def get_credentials_path(self) -> Optional[str]:
        pass

    @abstractmethod
    def validate_credentials(self) -> bool:
        pass


class IEmailReader(ABC):
    @abstractmethod
    def get_unread_emails(self, max_results: int) -> List[Dict[str, Any]]:
        pass


class StudentFactory(ABC):
    """Factory Method para crear estudiantes desde diferentes fuentes"""

    @abstractmethod
    def get_students(self, source) -> tuple[Student, ...]:
        pass

    @abstractmethod
    def _read_data(self, source) -> DataFrame:
        pass

    @abstractmethod
    def _format_student(self, data: dict) -> Student:
        pass
