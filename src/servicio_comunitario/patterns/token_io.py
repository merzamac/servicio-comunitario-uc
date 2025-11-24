from pathlib import Path
from google.oauth2.credentials import Credentials
from pickle import load, dump


class TokenIO:
    @staticmethod
    def read_token(token_path: Path) -> Credentials:
        with open(token_path, "rb") as token_file:
            return load(token_file)

    @staticmethod
    def write_token(credential: Credentials, token_path: Path) -> None:
        with open(token_path, "wb") as token:
            dump(credential, token)
