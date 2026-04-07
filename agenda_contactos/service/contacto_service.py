from model.contacto import Contacto

class ContactoService:
    def __init__(self, contacto_repository, grupo_repository):
        self.contacto_repository = contacto_repository
        self.grupo_repository = grupo_repository

    def crear_contacto(self, nombre, telefono, grupo_uuid):
        nombre = nombre.strip()
        telefono = telefono.strip()

        if not nombre:
            raise ValueError("El nombre del contacto es obligatorio.")

        if not telefono:
            raise ValueError("El teléfono es obligatorio.")

        if not telefono.isdigit():
            raise ValueError("El teléfono debe contener solo números.")

        grupo = self.grupo_repository.obtener_por_uuid(grupo_uuid)
        if grupo is None:
            raise ValueError("Debe seleccionar un grupo válido.")

        contacto = Contacto(nombre, telefono, grupo_uuid)
        self.contacto_repository.guardar(contacto)
        return contacto

    def listar_contactos(self):
        return self.contacto_repository.obtener_todos()

    def actualizar_contacto(self, uuid, nombre, telefono, grupo_uuid):
        nombre = nombre.strip()
        telefono = telefono.strip()

        if not nombre:
            raise ValueError("El nombre del contacto es obligatorio.")

        if not telefono:
            raise ValueError("El teléfono es obligatorio.")

        if not telefono.isdigit():
            raise ValueError("El teléfono debe contener solo números.")

        grupo = self.grupo_repository.obtener_por_uuid(grupo_uuid)
        if grupo is None:
            raise ValueError("Debe seleccionar un grupo válido.")

        actualizado = self.contacto_repository.actualizar(uuid, nombre, telefono, grupo_uuid)
        if not actualizado:
            raise ValueError("Contacto no encontrado.")

    def eliminar_contacto(self, uuid):
        self.contacto_repository.eliminar(uuid)

    def buscar_contactos(self, texto):
        return self.contacto_repository.buscar_por_nombre(texto)

    def obtener_contactos_por_grupo(self, grupo_uuid):
        return self.contacto_repository.obtener_por_grupo(grupo_uuid)