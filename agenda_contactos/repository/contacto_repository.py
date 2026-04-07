class ContactoRepository:
    def __init__(self):
        self.contactos = []

    def guardar(self, contacto):
        self.contactos.append(contacto)

    def obtener_todos(self):
        return self.contactos

    def obtener_por_uuid(self, uuid):
        for contacto in self.contactos:
            if contacto.uuid == uuid:
                return contacto
        return None

    def actualizar(self, uuid, nombre, telefono, grupo_uuid):
        contacto = self.obtener_por_uuid(uuid)
        if contacto:
            contacto.nombre = nombre
            contacto.telefono = telefono
            contacto.grupo_uuid = grupo_uuid
            return True
        return False

    def eliminar(self, uuid):
        self.contactos = [c for c in self.contactos if c.uuid != uuid]

    def buscar_por_nombre(self, texto):
        return [c for c in self.contactos if texto.lower() in c.nombre.lower()]

    def obtener_por_grupo(self, grupo_uuid):
        return [c for c in self.contactos if c.grupo_uuid == grupo_uuid]