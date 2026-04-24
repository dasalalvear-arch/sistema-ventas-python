"""Module providing a function printing python version."""
import tkinter as tk
from tkinter import messagebox
from Conexiondb import crear_conexion
from menu_principal import abrir_menu_principal
def centrar_ventana(root, ancho_ventana, alto_ventana):
    ancho_pantalla = root.winfo_screenwidth()
    alto_pantalla = root.winfo_screenheight()
    x = int((ancho_pantalla / 2) - (ancho_ventana / 2))
    y = int((alto_pantalla / 2) - (alto_ventana / 2))
    root.geometry(f'{ancho_ventana}x{alto_ventana}+{x}+{y}')
def iniciar_login():
    root = tk.Tk()
    root.title("Florería - Login")
    centrar_ventana(root, 600, 500)
    root.resizable(False, False)

    tk.Label(root, text="Correo:", font=("Arial", 23, "bold")).pack(pady=30)
    correo_entry = tk.Entry(root, font=("Arial",20))
    correo_entry.pack()

    tk.Label(root, text="Contraseña:",font=("Arial", 23, "bold")).pack(pady=30)
    pass_entry = tk.Entry(root, font=("Arial",20), show="*")
    pass_entry.pack()

    def verificar_login():
        correo = correo_entry.get()
        password = pass_entry.get()

        conexion = crear_conexion()
        if conexion:
            cursor = conexion.cursor()
            cursor.execute("SELECT * FROM Usuario WHERE Correo=%s AND Password=%s", (correo, password))
            usuario = cursor.fetchone()
            conexion.close()

            if usuario:
                messagebox.showinfo("Bienvenido", f"Hola {usuario[1]} {usuario[5]}")
                root.destroy()
                abrir_menu_principal()
            else:
                messagebox.showerror("Error", "Credenciales incorrectas")

    tk.Button(root, text="Ingresar", command=verificar_login, font=("Arial", 23, "bold")).pack(pady=40)
    root.mainloop()
