from model.grupo import Grupo

class GrupoService:
    def __init__(self, grupo_repository):
        self.grupo_repository = grupo_repository

    def crear_grupo(self, nombre):
        nombre = nombre.strip()

        if not nombre:
            raise ValueError("El nombre del grupo es obligatorio.")

        if self.grupo_repository.obtener_por_nombre(nombre):
            raise ValueError("Ese grupo ya existe.")

        grupo = Grupo(nombre)
        self.grupo_repository.guardar(grupo)
        return grupo

    def listar_grupos(self):
        return self.grupo_repository.obtener_todos()

    def actualizar_grupo(self, uuid, nuevo_nombre):
        nuevo_nombre = nuevo_nombre.strip()

        if not nuevo_nombre:
            raise ValueError("El nombre del grupo es obligatorio.")

        actualizado = self.grupo_repository.actualizar(uuid, nuevo_nombre)
        if not actualizado:
            raise ValueError("Grupo no encontrado.")

    def eliminar_grupo(self, uuid):
        self.grupo_repository.eliminar(uuid)

    def obtener_grupo_por_uuid(self, uuid):
        return self.grupo_repository.obtener_por_uuid(uuid)

    def obtener_grupo_por_nombre(self, nombre):
        return self.grupo_repository.obtener_por_nombre(nombre)