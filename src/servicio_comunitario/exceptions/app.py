class BotException(Exception):...

class CredentialFileNotFoundException(BotException):
    def __init__(self)->None:
        super().__init__("Credentials file must be located at: auth/credentials.json")
