from pathlib import Path
from servicio_comunitario.types import SuffixTypes


class ReadDir:

    @staticmethod
    def execute(dir_path: Path, pattern: str) -> tuple[Path, ...]:
        """
        Execute the reading of files in a directory with a specific pattern.

        Args:
            dir_path (str): The path to the directory to read.
            pattern (str): The pattern to filter by (e.g., '*.txt').
        """
        files: tuple[Path, ...] = tuple(dir_path.rglob(pattern, case_sensitive=False))
        return files


class ReadInputDir:

    @staticmethod
    def execute(input_dir: Path) -> Path:
        input_files: tuple[Path, ...] = (
            *ReadDir.execute(input_dir, f"*{SuffixTypes.XLSX.value}"),
        )
        if not input_files:
            raise FileNotFoundError(
                "No se encontraron archivos en la carpeta de entrada."
            )

        if len(input_files) > 1:
            raise ValueError("Se encontraron varios archivos en la carpeta de entrada.")
        return input_files

