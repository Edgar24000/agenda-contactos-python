import uuid

class Grupo:
    def __init__(self, nombre: str):
        self.uuid = str(uuid.uuid4())
        self.nombre = nombre