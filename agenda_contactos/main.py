from repository.grupo_repository import GrupoRepository
from repository.contacto_repository import ContactoRepository
from service.grupo_service import GrupoService
from service.contacto_service import ContactoService
from ui.app_window import AppWindow

def main():
    grupo_repository = GrupoRepository()
    contacto_repository = ContactoRepository()

    grupo_service = GrupoService(grupo_repository)
    contacto_service = ContactoService(contacto_repository, grupo_repository)

    familia = grupo_service.crear_grupo("Familia")
    amigos = grupo_service.crear_grupo("Amigos")
    trabajo = grupo_service.crear_grupo("Trabajo")

    contacto_service.crear_contacto("Carlos", "8090000000", familia.uuid)
    contacto_service.crear_contacto("Ana", "8091111111", amigos.uuid)
    contacto_service.crear_contacto("Luis", "8092222222", trabajo.uuid)

    app = AppWindow(grupo_service, contacto_service)
    app.run()

if __name__ == "__main__":
    main()