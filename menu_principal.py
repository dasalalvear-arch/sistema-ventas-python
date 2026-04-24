import tkinter as tk
from tkinter import ttk
from Ventas import abrir_ventas
from historial_ventas import abrir_historial
from analisis_reportes import abrir_analisis_reportes
from compras import abrir_compras
def centrar_ventana(root, ancho_ventana, alto_ventana):
    ancho_pantalla = root.winfo_screenwidth()
    alto_pantalla = root.winfo_screenheight()
    x = int((ancho_pantalla / 2) - (ancho_ventana / 2))
    y = int((alto_pantalla / 2) - (alto_ventana / 2))
    root.geometry(f'{ancho_ventana}x{alto_ventana}+{x}+{y}')
def abrir_menu_principal():
    root = tk.Tk()
    root.title("Menú Principal - Florería")
    centrar_ventana(root, 1200, 800)
    root.resizable(False, False)
    
    # Configuramos estilos para botones más grandes
    style = ttk.Style()
    style.theme_use("clam") # 'clam' permite mejor personalización de colores y tamaños
    style.configure("Grand.TButton",
                    font=("Arial", 14, "bold"),
                    padding=15,    # Relleno interno para hacerlo más alto
                    background="#F48FB1",
                    foreground="white")
    style.map("Grand.TButton", background=[("active", "#EC407A")])

    ttk.Label(root, text="🌸 MENÚ PRINCIPAL 🌸", font=("Arial", 24, "bold")).pack(pady=40)

    # Contenedor para centrar y organizar los botones
    frame_botones = ttk.Frame(root)
    frame_botones.pack(pady=10)

    # Usamos el estilo 'Grand.TButton' y aumentamos el width
    ttk.Button(frame_botones, text="Gestión de Ventas", width=30, style="Grand.TButton", 
               command=lambda: abrir_ventas(root)).pack(pady=15)
               
    ttk.Button(frame_botones, text="Historial de Ventas", width=30, style="Grand.TButton", 
               command=lambda: abrir_historial(root)).pack(pady=15)
               
    ttk.Button(frame_botones, text="Análisis y Reportes", width=30, style="Grand.TButton", 
               command=lambda: abrir_analisis_reportes(root)).pack(pady=15)
               
    ttk.Button(frame_botones, text="Compras / Insumos", width=30, style="Grand.TButton", 
               command=lambda: abrir_compras(root)).pack(pady=15)
               
    ttk.Button(frame_botones, text="Cerrar Sesión", width=30, style="Grand.TButton", 
               command=lambda: cerrar_sesion(root)).pack(pady=30)

    root.mainloop()

def cerrar_sesion(root):
    root.destroy()
    from login import iniciar_login
    iniciar_login()
