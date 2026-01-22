from enum import StrEnum

HEADER_ROW: int = 7


class Header(StrEnum):
    ID = "CÉDULA"
    FIRST_NAME = "NOMBRE 1"
    MIDDLE_NAME = "NOMBRE 2"
    LAST_NAME = "APELLIDO 1"
    # SECOND_LAST_NAME = "APELLIDO 2"
    EMAIL = "CORREO"
    PHONE_NUMBER = "TELÉFONO"
    TUTOR = "TUTOR"
    DATE = "FECHA"
