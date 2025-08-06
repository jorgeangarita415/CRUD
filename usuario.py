# usuario.py

from database import get_connection

def crear_usuario(nombre, correo):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usuarios (nombre, correo) VALUES (%s, %s)", (nombre, correo))
    conn.commit()
    cursor.close()
    conn.close()

def listar_usuarios():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    cursor.close()
    conn.close()
    return usuarios

def actualizar_usuario(id_usuario, nombre, correo):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE usuarios SET nombre=%s, correo=%s WHERE id=%s", (nombre, correo, id_usuario))
    conn.commit()
    cursor.close()
    conn.close()

def eliminar_usuario(id_usuario):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM usuarios WHERE id=%s", (id_usuario,))
    conn.commit()
    cursor.close()
    conn.close()
