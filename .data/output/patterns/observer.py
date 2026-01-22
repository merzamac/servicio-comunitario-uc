from abc import ABC, abstractmethod
from typing import List, Any, Dict

# Patrón Observer
class EmailObserver(ABC):
    @abstractmethod
    def update(self, event_type: str, data: Any):
        pass

class EmailSubject:
    def __init__(self):
        self._observers: List[EmailObserver] = []
    
    def attach(self, observer: EmailObserver):
        self._observers.append(observer)
    
    def detach(self, observer: EmailObserver):
        self._observers.remove(observer)
    
    def notify(self, event_type: str, data: Any):
        for observer in self._observers:
            observer.update(event_type, data)

# Observadores concretos
class LoggingObserver(EmailObserver):
    def update(self, event_type: str, data: Any):
        if event_type == "email_received":
            email = data
            print(f"📨 [LOG] Email recibido: {email['subject']}")
        elif event_type == "processing_started":
            emails = data
            print(f"🔍 [LOG] Iniciando procesamiento de {len(emails)} emails")

class StatisticsObserver(EmailObserver):
    def __init__(self):
        self.stats = {
            'total_emails': 0,
            'emails_marked_read': 0,
            'total_attachments': 0
        }
    
    def update(self, event_type: str, data: Any):
        if event_type == "email_received":
            self.stats['total_emails'] += 1
            self.stats['total_attachments'] += data['attachments_count']
        elif event_type == "email_marked_read":
            self.stats['emails_marked_read'] += 1
    
    def get_statistics(self) -> Dict[str, int]:
        return self.stats.copy()