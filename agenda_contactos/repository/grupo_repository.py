class GrupoRepository:
    def __init__(self):
        self.grupos = []

    def guardar(self, grupo):
        self.grupos.append(grupo)

    def obtener_todos(self):
        return self.grupos

    def obtener_por_uuid(self, uuid):
        for grupo in self.grupos:
            if grupo.uuid == uuid:
                return grupo
        return None

    def obtener_por_nombre(self, nombre):
        for grupo in self.grupos:
            if grupo.nombre.lower() == nombre.lower():
                return grupo
        return None

    def actualizar(self, uuid, nuevo_nombre):
        grupo = self.obtener_por_uuid(uuid)
        if grupo:
            grupo.nombre = nuevo_nombre
            return True
        return False

    def eliminar(self, uuid):
        self.grupos = [grupo for grupo in self.grupos if grupo.uuid != uuid]