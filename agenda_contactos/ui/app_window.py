import tkinter as tk
from tkinter import ttk, messagebox

class AppWindow:
    def __init__(self, grupo_service, contacto_service):
        self.grupo_service = grupo_service
        self.contacto_service = contacto_service

        self.grupo_seleccionado_uuid = None
        self.contacto_seleccionado_uuid = None

        self.root = tk.Tk()
        self.root.title("Agenda de Contactos")
        self.root.geometry("1100x700")

        self.construir_ui()
        self.cargar_grupos()
        self.cargar_contactos()

    def construir_ui(self):
        self.root.columnconfigure(0, weight=1)
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(3, weight=1)

        titulo = tk.Label(
            self.root,
            text="Agenda de Contactos",
            font=("Arial", 18, "bold")
        )
        titulo.grid(row=0, column=0, columnspan=2, pady=10)

        frame_grupos = tk.Frame(self.root, bd=1, relief="solid", padx=10, pady=10)
        frame_grupos.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        tk.Label(frame_grupos, text="Gestión de Grupos", font=("Arial", 12, "bold")).grid(
            row=0, column=0, columnspan=3, pady=5
        )

        tk.Label(frame_grupos, text="Nombre del grupo:").grid(row=1, column=0, sticky="w")
        self.entry_grupo = tk.Entry(frame_grupos, width=25)
        self.entry_grupo.grid(row=1, column=1, padx=5, pady=5)

        tk.Button(frame_grupos, text="Agregar", command=self.agregar_grupo).grid(row=2, column=0, pady=5)
        tk.Button(frame_grupos, text="Actualizar", command=self.actualizar_grupo).grid(row=2, column=1, pady=5)
        tk.Button(frame_grupos, text="Eliminar", command=self.eliminar_grupo).grid(row=2, column=2, pady=5)

        self.tree_grupos = ttk.Treeview(
            frame_grupos,
            columns=("uuid", "nombre"),
            show="headings",
            height=8
        )
        self.tree_grupos.grid(row=3, column=0, columnspan=3, pady=10, sticky="nsew")

        self.tree_grupos.heading("uuid", text="UUID")
        self.tree_grupos.heading("nombre", text="Grupo")

        self.tree_grupos.column("uuid", width=180)
        self.tree_grupos.column("nombre", width=120)

        self.tree_grupos.bind("<<TreeviewSelect>>", self.seleccionar_grupo)

        frame_contactos = tk.Frame(self.root, bd=1, relief="solid", padx=10, pady=10)
        frame_contactos.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

        tk.Label(frame_contactos, text="Gestión de Contactos", font=("Arial", 12, "bold")).grid(
            row=0, column=0, columnspan=4, pady=5
        )

        tk.Label(frame_contactos, text="Nombre:").grid(row=1, column=0, sticky="w")
        self.entry_nombre = tk.Entry(frame_contactos, width=20)
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_contactos, text="Teléfono:").grid(row=1, column=2, sticky="w")
        self.entry_telefono = tk.Entry(frame_contactos, width=20)
        self.entry_telefono.grid(row=1, column=3, padx=5, pady=5)

        tk.Label(frame_contactos, text="Grupo:").grid(row=2, column=0, sticky="w")
        self.combo_grupo = ttk.Combobox(frame_contactos, state="readonly", width=18)
        self.combo_grupo.grid(row=2, column=1, padx=5, pady=5)

        tk.Button(frame_contactos, text="Agregar", command=self.agregar_contacto).grid(row=3, column=0, pady=5)
        tk.Button(frame_contactos, text="Actualizar", command=self.actualizar_contacto).grid(row=3, column=1, pady=5)
        tk.Button(frame_contactos, text="Eliminar", command=self.eliminar_contacto).grid(row=3, column=2, pady=5)
        tk.Button(frame_contactos, text="Limpiar", command=self.limpiar_formulario_contacto).grid(row=3, column=3, pady=5)

        tk.Label(frame_contactos, text="Buscar contacto:").grid(row=4, column=0, sticky="w")
        self.entry_buscar = tk.Entry(frame_contactos, width=20)
        self.entry_buscar.grid(row=4, column=1, padx=5, pady=5)
        tk.Button(frame_contactos, text="Buscar", command=self.buscar_contacto).grid(row=4, column=2, pady=5)
        tk.Button(frame_contactos, text="Mostrar todos", command=self.cargar_contactos).grid(row=4, column=3, pady=5)

        tk.Label(frame_contactos, text="Filtrar por grupo:").grid(row=5, column=0, sticky="w")
        self.combo_filtro_grupo = ttk.Combobox(frame_contactos, state="readonly", width=18)
        self.combo_filtro_grupo.grid(row=5, column=1, padx=5, pady=5)
        tk.Button(frame_contactos, text="Filtrar", command=self.filtrar_por_grupo).grid(row=5, column=2, pady=5)

        frame_tabla = tk.Frame(self.root, bd=1, relief="solid", padx=10, pady=10)
        frame_tabla.grid(row=3, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")

        self.root.rowconfigure(3, weight=1)
        frame_tabla.rowconfigure(0, weight=1)
        frame_tabla.columnconfigure(0, weight=1)

        self.tree_contactos = ttk.Treeview(
            frame_tabla,
            columns=("uuid", "nombre", "telefono", "grupo"),
            show="headings"
        )
        self.tree_contactos.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree_contactos.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.tree_contactos.configure(yscrollcommand=scrollbar.set)

        self.tree_contactos.heading("uuid", text="UUID")
        self.tree_contactos.heading("nombre", text="Nombre")
        self.tree_contactos.heading("telefono", text="Teléfono")
        self.tree_contactos.heading("grupo", text="Grupo")

        self.tree_contactos.column("uuid", width=220)
        self.tree_contactos.column("nombre", width=180)
        self.tree_contactos.column("telefono", width=150)
        self.tree_contactos.column("grupo", width=150)

        self.tree_contactos.bind("<<TreeviewSelect>>", self.seleccionar_contacto)

    def cargar_grupos(self):
        for item in self.tree_grupos.get_children():
            self.tree_grupos.delete(item)

        grupos = self.grupo_service.listar_grupos()
        nombres = [grupo.nombre for grupo in grupos]

        self.combo_grupo["values"] = nombres
        self.combo_filtro_grupo["values"] = nombres

        for grupo in grupos:
            self.tree_grupos.insert("", tk.END, values=(grupo.uuid, grupo.nombre))

    def cargar_contactos(self):
        self.limpiar_tabla_contactos()
        contactos = self.contacto_service.listar_contactos()

        for contacto in contactos:
            grupo = self.grupo_service.obtener_grupo_por_uuid(contacto.grupo_uuid)
            nombre_grupo = grupo.nombre if grupo else "Sin grupo"

            self.tree_contactos.insert(
                "",
                tk.END,
                values=(contacto.uuid, contacto.nombre, contacto.telefono, nombre_grupo)
            )

    def limpiar_tabla_contactos(self):
        for item in self.tree_contactos.get_children():
            self.tree_contactos.delete(item)

    def agregar_grupo(self):
        try:
            self.grupo_service.crear_grupo(self.entry_grupo.get())
            self.entry_grupo.delete(0, tk.END)
            self.cargar_grupos()
            messagebox.showinfo("Éxito", "Grupo agregado correctamente.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def seleccionar_grupo(self, event):
        seleccion = self.tree_grupos.selection()
        if not seleccion:
            return

        item = self.tree_grupos.item(seleccion[0])
        valores = item["values"]

        self.grupo_seleccionado_uuid = valores[0]
        self.entry_grupo.delete(0, tk.END)
        self.entry_grupo.insert(0, valores[1])

    def actualizar_grupo(self):
        if not self.grupo_seleccionado_uuid:
            messagebox.showwarning("Advertencia", "Seleccione un grupo.")
            return

        try:
            self.grupo_service.actualizar_grupo(self.grupo_seleccionado_uuid, self.entry_grupo.get())
            self.entry_grupo.delete(0, tk.END)
            self.grupo_seleccionado_uuid = None
            self.cargar_grupos()
            self.cargar_contactos()
            messagebox.showinfo("Éxito", "Grupo actualizado correctamente.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def eliminar_grupo(self):
        if not self.grupo_seleccionado_uuid:
            messagebox.showwarning("Advertencia", "Seleccione un grupo.")
            return

        self.grupo_service.eliminar_grupo(self.grupo_seleccionado_uuid)
        self.entry_grupo.delete(0, tk.END)
        self.grupo_seleccionado_uuid = None
        self.cargar_grupos()
        self.cargar_contactos()
        messagebox.showinfo("Éxito", "Grupo eliminado correctamente.")

    def obtener_uuid_grupo_desde_combobox(self, nombre_grupo):
        grupo = self.grupo_service.obtener_grupo_por_nombre(nombre_grupo)
        return grupo.uuid if grupo else None

    def agregar_contacto(self):
        try:
            grupo_uuid = self.obtener_uuid_grupo_desde_combobox(self.combo_grupo.get())
            self.contacto_service.crear_contacto(
                self.entry_nombre.get(),
                self.entry_telefono.get(),
                grupo_uuid
            )
            self.cargar_contactos()
            self.limpiar_formulario_contacto()
            messagebox.showinfo("Éxito", "Contacto agregado correctamente.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def seleccionar_contacto(self, event):
        seleccion = self.tree_contactos.selection()
        if not seleccion:
            return

        item = self.tree_contactos.item(seleccion[0])
        valores = item["values"]

        self.contacto_seleccionado_uuid = valores[0]
        self.entry_nombre.delete(0, tk.END)
        self.entry_nombre.insert(0, valores[1])

        self.entry_telefono.delete(0, tk.END)
        self.entry_telefono.insert(0, valores[2])

        self.combo_grupo.set(valores[3])

    def actualizar_contacto(self):
        if not self.contacto_seleccionado_uuid:
            messagebox.showwarning("Advertencia", "Seleccione un contacto.")
            return

        try:
            grupo_uuid = self.obtener_uuid_grupo_desde_combobox(self.combo_grupo.get())
            self.contacto_service.actualizar_contacto(
                self.contacto_seleccionado_uuid,
                self.entry_nombre.get(),
                self.entry_telefono.get(),
                grupo_uuid
            )
            self.cargar_contactos()
            self.limpiar_formulario_contacto()
            messagebox.showinfo("Éxito", "Contacto actualizado correctamente.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def eliminar_contacto(self):
        if not self.contacto_seleccionado_uuid:
            messagebox.showwarning("Advertencia", "Seleccione un contacto.")
            return

        self.contacto_service.eliminar_contacto(self.contacto_seleccionado_uuid)
        self.cargar_contactos()
        self.limpiar_formulario_contacto()
        messagebox.showinfo("Éxito", "Contacto eliminado correctamente.")

    def buscar_contacto(self):
        texto = self.entry_buscar.get().strip()

        self.limpiar_tabla_contactos()

        if not texto:
            self.cargar_contactos()
            return

        resultados = self.contacto_service.buscar_contactos(texto)

        for contacto in resultados:
            grupo = self.grupo_service.obtener_grupo_por_uuid(contacto.grupo_uuid)
            nombre_grupo = grupo.nombre if grupo else "Sin grupo"

            self.tree_contactos.insert(
                "",
                tk.END,
                values=(contacto.uuid, contacto.nombre, contacto.telefono, nombre_grupo)
            )

    def filtrar_por_grupo(self):
        nombre_grupo = self.combo_filtro_grupo.get()
        grupo_uuid = self.obtener_uuid_grupo_desde_combobox(nombre_grupo)

        self.limpiar_tabla_contactos()

        if not grupo_uuid:
            self.cargar_contactos()
            return

        contactos = self.contacto_service.obtener_contactos_por_grupo(grupo_uuid)

        for contacto in contactos:
            self.tree_contactos.insert(
                "",
                tk.END,
                values=(contacto.uuid, contacto.nombre, contacto.telefono, nombre_grupo)
            )

    def limpiar_formulario_contacto(self):
        self.contacto_seleccionado_uuid = None
        self.entry_nombre.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)
        self.combo_grupo.set("")

    def run(self):
        self.root.mainloop()