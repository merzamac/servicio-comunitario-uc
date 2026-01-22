from dataclasses import dataclass
from servicio_comunitario.domain.headers import Header


@dataclass(frozen=True)
class Student:
    id: str
    first_name: str
    second_name: str
    last_name: str
    email: str
    phone_number: str

    @classmethod
    def from_dict(cls, data: dict) -> "Student":
        """Factory method para centralizar el formateo y limpieza."""
        return cls(
            id=str(data.get(Header.ID, "")).strip().upper(),
            first_name=str(data.get(Header.FIRST_NAME, "")).strip().upper(),
            second_name=str(data.get(Header.MIDDLE_NAME, "")).strip().upper(),
            last_name=str(data.get(Header.LAST_NAME, "")).strip().upper(),
            email=str(data.get(Header.EMAIL, "")).strip().lower(),
            phone_number=str(data.get(Header.PHONE_NUMBER, "")).strip(),
        )
