# main.py

import tkinter as tk
from tkinter import ttk, messagebox
import usuario

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("CRUD MySQL con Tkinter")
        self.root.geometry("600x400")

        # Campos
        self.nombre_var = tk.StringVar()
        self.correo_var = tk.StringVar()

        tk.Label(root, text="Nombre").pack()
        tk.Entry(root, textvariable=self.nombre_var).pack()

        tk.Label(root, text="Correo").pack()
        tk.Entry(root, textvariable=self.correo_var).pack()

        # Botones
        tk.Button(root, text="Crear", command=self.crear).pack(pady=5)
        tk.Button(root, text="Actualizar", command=self.actualizar).pack()
        tk.Button(root, text="Eliminar", command=self.eliminar).pack()

        # Tabla
        self.tabla = ttk.Treeview(root, columns=("ID", "Nombre", "Correo"), show="headings")
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Correo", text="Correo")
        self.tabla.pack(expand=True, fill="both")
        self.tabla.bind("<<TreeviewSelect>>", self.on_select)

        self.cargar_datos()

    def cargar_datos(self):
        for row in self.tabla.get_children():
            self.tabla.delete(row)
        for usuario_data in usuario.listar_usuarios():
            self.tabla.insert("", "end", values=usuario_data)

    def crear(self):
        nombre = self.nombre_var.get()
        correo = self.correo_var.get()
        if nombre and correo:
            usuario.crear_usuario(nombre, correo)
            self.cargar_datos()
            self.nombre_var.set("")
            self.correo_var.set("")
        else:
            messagebox.showwarning("Campos vacíos", "Por favor, completa todos los campos.")

    def on_select(self, event):
        selected = self.tabla.selection()
        if selected:
            values = self.tabla.item(selected[0], "values")
            self.nombre_var.set(values[1])
            self.correo_var.set(values[2])

    def actualizar(self):
        selected = self.tabla.selection()
        if not selected:
            messagebox.showinfo("Seleccionar", "Selecciona un usuario para actualizar.")
            return
        id_usuario = self.tabla.item(selected[0], "values")[0]
        nombre = self.nombre_var.get()
        correo = self.correo_var.get()
        usuario.actualizar_usuario(id_usuario, nombre, correo)
        self.cargar_datos()

    def eliminar(self):
        selected = self.tabla.selection()
        if not selected:
            messagebox.showinfo("Seleccionar", "Selecciona un usuario para eliminar.")
            return
        id_usuario = self.tabla.item(selected[0], "values")[0]
        confirm = messagebox.askyesno("Confirmar", "¿Estás seguro de eliminar este usuario?")
        if confirm:
            usuario.eliminar_usuario(id_usuario)
            self.cargar_datos()
            self.nombre_var.set("")
            self.correo_var.set("")

# Iniciar aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
