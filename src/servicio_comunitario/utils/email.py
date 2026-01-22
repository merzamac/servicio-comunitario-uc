from re import search


def extract_email(texto) -> str | None:
    """Extrae el correo encontrado"""
    if not texto:
        return None
    match = search(r"<([^>]+@[^>]+)>", texto)
    return match.group(1) if match else None
