from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional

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