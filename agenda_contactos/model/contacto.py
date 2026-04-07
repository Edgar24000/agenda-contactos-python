import uuid

class Contacto:
    def __init__(self, nombre: str, telefono: str, grupo_uuid: str):
        self.uuid = str(uuid.uuid4())
        self.nombre = nombre
        self.telefono = telefono
        self.grupo_uuid = grupo_uuid