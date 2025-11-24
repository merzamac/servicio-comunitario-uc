from typing import List, Dict, Any
from servicio_comunitario.patterns.interfaces import IEmailProcessor, IEmailMarkdown
from servicio_comunitario.patterns.observer import EmailObserver, EmailSubject

# Patrón Observer + Template Method
class EmailProcessor(IEmailProcessor, IEmailMarkdown):
    def __init__(self):
        self._observers = EmailSubject()
    
    def add_observer(self, observer: EmailObserver):
        """Agregar observadores"""
        self._observers.attach(observer)
    
    def process_emails(self, emails: List[Dict[str, Any]]) -> None:
        """Template Method Pattern"""
        if not emails:
            self._notify_observers("no_emails", [])
            return
        
        self._notify_observers("processing_started", emails)
        
        for email in emails:
            self._process_single_email(email)
        
        self._notify_observers("processing_completed", emails)
    
    def _process_single_email(self, email: Dict[str, Any]) -> None:
        """Método template que puede ser extendido"""
        # Notificar sobre nuevo email
        self._notify_observers("email_received", email)
        
        # Procesar el email (puede ser extendido por subclases)
        self._read_email_content(email)
        
        # Marcar como leído
        if self.mark_as_read(email['id']):
            self._notify_observers("email_marked_read", email)
    
    def _read_email_content(self, email: Dict[str, Any]) -> None:
        """Lee el contenido del email"""
        print(f"📧 Procesando: {email['subject']}")
        print(f"   👤 De: {email['sender']['name']} ({email['sender']['email']})")
        print(f"   📅 Fecha: {email['timestamp']}")
        print(f"   📝 Vista previa: {email['snippet'][:100]}...")
        print(f"   📎 Adjuntos: {email['attachments_count']}")
        print("-" * 60)
    
    def mark_as_read(self, email_id: str) -> bool:
        """Marca un email como leído"""
        try:
            # Implementación para marcar como leído
            print(f"📭 Marcando email {email_id[:10]}... como leído")
            return True
        except Exception as e:
            print(f"❌ Error marcando como leído: {e}")
            return False
    
    def _notify_observers(self, event_type: str, data: Any):
        """Notifica a todos los observadores"""
        self._observers.notify(event_type, data)