from polars.datatypes.classes import Utf8
from servicio_comunitario.domain.headers import Header

SCHEMA: dict = {
    Header.ID: Utf8,
    Header.FIRST_NAME: Utf8,
    Header.MIDDLE_NAME: Utf8,
    Header.LAST_NAME: Utf8,
    # Header.SECOND_LAST_NAME: Utf8,
    Header.EMAIL: Utf8,
    Header.PHONE_NUMBER: Utf8,
    Header.TUTOR: Utf8,
    Header.DATE: Utf8,
}
