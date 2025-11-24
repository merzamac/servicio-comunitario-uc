import ezgmail
from servicio_comunitario.config import credential
def test_hola():
    ezgmail.init(credentialsFile=credential)
    ezgmail.LOGGED_IN
    print("✅ Autenticado automáticamente con token guardado")