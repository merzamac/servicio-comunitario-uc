from servicio_comunitario.reader.read_dir import ReadInputDir
from pathlib import Path
from polars import DataFrame, read_excel
from servicio_comunitario.domain.models import Student
from servicio_comunitario.domain.headers import Header, HEADER_ROW
from servicio_comunitario.infrastructure.excel.schema import SCHEMA


class StudentRepository:
    """Encapsula la lógica de obtención de datos (Data Access Layer)."""

    @staticmethod
    def get_raw_dataframe(input_dir: Path) -> DataFrame:
        excel_path = ReadInputDir.execute(input_dir)
        return read_excel(
            excel_path,
            read_options={"header_row": HEADER_ROW},
            infer_schema_length=0,
            schema_overrides=SCHEMA,
        ).select(tuple(Header))


class StudentService:
    """Coordina la transformación de datos (Business Logic Layer)."""

    def __init__(self, repository: StudentRepository = StudentRepository()):
        self.repository = repository

    def get_all_students(self, input_dir: Path) -> tuple[Student, ...]:
        df = self.repository.get_raw_dataframe(input_dir)

        # Uso de list comprehension para mayor legibilidad y performance
        return tuple(Student.from_dict(row) for row in df.to_dicts())
