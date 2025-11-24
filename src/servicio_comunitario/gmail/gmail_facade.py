from typing import List, Dict, Any
from pathlib import Path
from servicio_comunitario.gmail.authentication.gmail_authenticator import GmailAuthenticator
from servicio_comunitario.gmail.gmail_reader import GmailEmailReader
from servicio_comunitario.gmail.gmail_processor import EmailProcessor
from servicio_comunitario.gmail.patterns.observer import LoggingObserver, StatisticsObserver

# Patrón Facade - Proporciona una interfaz simple al cliente
class GmailBotFacade:
    def __init__(self, credentials_path: Path):
        self._authenticator = GmailAuthenticator(credentials_path)
        #self._email_reader = GmailEmailReader()
        self._email_processor = EmailProcessor()
        self._stats_observer = StatisticsObserver()
        
        # Configurar observadores
        self._setup_observers()
    
    def _setup_observers(self):
        """Configura los observadores (Principio OCP)"""
        self._email_processor.add_observer(LoggingObserver())
        self._email_processor.add_observer(self._stats_observer)
    
    def run(self, max_emails: int = 20) -> bool:
        """Método principal que orquesta todo el proceso"""
        # 1. Autenticación
        if not self._authenticator.authenticate():
            return False
        
        # 2. Lectura de emails
        print("📨 Obteniendo emails no leídos...")
        unread_emails = self._email_reader.get_unread_emails(max_emails)
        
        if not unread_emails:
            print("📭 No hay emails no leídos")
            return True
        
        print(f"✅ Encontrados {len(unread_emails)} emails no leídos")
        
        # 3. Procesamiento
        self._email_processor.process_emails(unread_emails)
        
        # 4. Mostrar estadísticas
        self._show_statistics()
        
        return True
    
    def _show_statistics(self):
        """Muestra estadísticas del procesamiento"""
        stats = self._stats_observer.get_statistics()
        print("\n📊 ESTADÍSTICAS:")
        print(f"   • Total emails procesados: {stats['total_emails']}")
        print(f"   • Emails marcados como leídos: {stats['emails_marked_read']}")
        print(f"   • Total adjuntos: {stats['total_attachments']}")