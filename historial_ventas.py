# historial_ventas.py

import tkinter as tk
import openpyxl
from datetime import datetime
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from Conexiondb import crear_conexion
def centrar_ventana(root, ancho_ventana, alto_ventana):
    ancho_pantalla = root.winfo_screenwidth()
    alto_pantalla = root.winfo_screenheight()
    x = int((ancho_pantalla / 2) - (ancho_ventana / 2))
    y = int((alto_pantalla / 2) - (alto_ventana / 2))
    root.geometry(f'{ancho_ventana}x{alto_ventana}+{x}+{y}')
# Preparación para Excel
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Historial Ventas"

def abrir_historial(prev_root=None):
    if prev_root:
        prev_root.destroy()

    root = tk.Tk()
    root.title("Historial de Ventas - Florería")
    centrar_ventana(root, 1200, 800) # Aumentamos un poco el ancho para la nueva columna
    root.resizable(False, False)

    # Estilos
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", rowheight=25)

    ttk.Label(root, text="📋 HISTORIAL DE VENTAS", font=("Arial", 20, "bold"), foreground="#AD1457").pack(pady=15)

    # --- FRAME DE FILTROS ---
    frame_filters = ttk.LabelFrame(root, text="Filtros de Búsqueda", padding=10)
    frame_filters.pack(pady=5, padx=20, fill="x")

    # Fila 1: Fechas
    ttk.Label(frame_filters, text="Fecha Inicio (YYYY-MM-DD):", font=("Arial", 12, "bold")).grid(row=0, column=0, padx=5, pady=5, sticky="e")
    ei = DateEntry(
    frame_filters,
    width=15,
    date_pattern="yyyy-mm-dd",   # Para tu formato
    font=("Arial", 12),
    background="darkblue",
    foreground="white",
    borderwidth=2
)
    ei.grid(row=0, column=1, padx=5, pady=5)

    ttk.Label(frame_filters, text="Fecha Fin (YYYY-MM-DD):", font=("Arial", 12, "bold")).grid(row=0, column=2, padx=5, pady=5, sticky="e")
    ef = DateEntry(
    frame_filters,
    width=15,
    date_pattern="yyyy-mm-dd",
    font=("Arial", 12),
    background="darkblue",
    foreground="white",
    borderwidth=2
)
    ef.grid(row=0, column=3, padx=5, pady=5)

    # Fila 2: Datos Específicos (ID, Cliente, Precio)
    ttk.Label(frame_filters, text="ID Venta:", font=("Arial", 12, "bold")).grid(row=1, column=0, padx=5, pady=5, sticky="e")
    entry_id = ttk.Entry(frame_filters, width=15, font=("Arial", 12, "normal"))
    entry_id.grid(row=1, column=1, padx=5, pady=5)

    ttk.Label(frame_filters, text="Cliente (Nombre):", font=("Arial", 12, "bold")).grid(row=1, column=2, padx=5, pady=5, sticky="e")
    ec = ttk.Entry(frame_filters, width=15, font=("Arial", 12, "normal"))
    ec.grid(row=1, column=3, padx=5, pady=5)

    ttk.Label(frame_filters, text="Precio Venta ($):", font=("Arial", 12, "bold")).grid(row=1, column=4, padx=5, pady=5, sticky="e")
    entry_precio = ttk.Entry(frame_filters, width=15, font=("Arial", 12, "normal"))
    entry_precio.grid(row=1, column=5, padx=5, pady=5)

    # --- TABLA (TREEVIEW) ---
    tree_frame = ttk.Frame(root)
    tree_frame.pack(fill="both", expand=True, padx=20, pady=10)

    # Agregamos 'Direccion' a las columnas
    cols = ("IDVenta", "Fecha", "Cliente", "Direccion", "Producto", "Cantidad", "Total")
    tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=15)

    # Configuración de cabeceras y columnas
    tree.heading("IDVenta", text="ID")
    tree.column("IDVenta", width=50, anchor="center")

    tree.heading("Fecha", text="Fecha")
    tree.column("Fecha", width=120, anchor="center")

    tree.heading("Cliente", text="Cliente")
    tree.column("Cliente", width=150, anchor="w")
    
    tree.heading("Direccion", text="Dirección") # Nueva Columna
    tree.column("Direccion", width=200, anchor="w")

    tree.heading("Producto", text="Producto")
    tree.column("Producto", width=120, anchor="center")

    tree.heading("Cantidad", text="Cant.")
    tree.column("Cantidad", width=60, anchor="center")

    tree.heading("Total", text="Total ($)")
    tree.column("Total", width=100, anchor="e")

    tree.pack(side="left", fill="both", expand=True)
    
    scrollbar = ttk.Scrollbar(tree_frame, command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    # --- FUNCIONES ---

    def cargar():
        # Obtener valores de los inputs
        fi = ei.get().strip()
        ff = ef.get().strip()
        cliente = ec.get().strip()
        id_venta = entry_id.get().strip()
        precio = entry_precio.get().strip()

        where = []

        # Validaciones y construcción del WHERE
        if fi:
            try: datetime.strptime(fi, "%Y-%m-%d"); where.append(f"V.Fecha >= '{fi}'")
            except ImportError: messagebox.showwarning("Error", "Fecha inicio inválida"); return

        if ff:
            try: datetime.strptime(ff, "%Y-%m-%d"); where.append(f"V.Fecha <= '{ff} 23:59:59'")
            except ImportError: messagebox.showwarning("Error", "Fecha fin inválida"); return

        if cliente:
            where.append(f"C.Name LIKE '%{cliente}%'",font=("Arial", 25, "bold"))
            
        if id_venta:
            if id_venta.isdigit():
                where.append(f"V.IDVenta = {id_venta}",font=("Arial", 25, "bold"))
            else:
                messagebox.showwarning("Error", "El ID de venta debe ser numérico")
                return

        if precio:
            # Buscamos coincidencias exactas o cercanas, aquí usaremos exacto para precio
            try:
                float(precio)
                where.append(f"V.Costo = {precio}",font=("Arial", 25, "bold"))
            except ImportError:
                messagebox.showwarning("Error", "El precio debe ser un número")
                return

        where_clause = "WHERE " + " AND ".join(where) if where else ""

        conn = crear_conexion()
        if not conn:
            return
            
        cur = conn.cursor()

        # Query Actualizada: Join con Pedido para obtener Dirección y Cantidad real
        query = f"""
            SELECT 
                V.IDVenta,
                V.Fecha,
                C.Name,
                Pe.Direccion,
                P.Name_Tipo,
                Pe.Cantidad_Compra,
                V.Costo
            FROM Venta V
            INNER JOIN Cliente C ON C.IDCliente = V.Cliente
            INNER JOIN Pedido Pe ON Pe.IDPedido = V.Num_Pedido
            INNER JOIN Inventario I ON I.IDInventario = V.Stock
            INNER JOIN Producto P ON P.IDProducto = I.Producto_IDProducto
            {where_clause}
            ORDER BY V.Fecha DESC
            LIMIT 1000;
        """

        try:
            cur.execute(query)
            rows = cur.fetchall()
        except ImportError as e:
            messagebox.showerror("Error SQL", str(e))
            conn.close()
            return

        conn.close()

        # Limpiar y rellenar tabla
        for i in tree.get_children(): 
            tree.delete(i)
        
        for r in rows:
            # Formatear el precio para que se vea bonito (opcional)
            lista_fila = list(r)
            # lista_fila[-1] es el Costo, lo formateamos con $
            # lista_fila[-1] = f"${lista_fila[-1]:,.0f}" 
            tree.insert("", "end", values=lista_fila)

    def exportar_excel():
        # Limpiar hoja antes de escribir
        ws.delete_rows(1, ws.max_row)
        ws.append(cols) # Encabezados
        
        for item in tree.get_children():
            ws.append(tree.item(item)["values"], font=("Arial", 25, "bold"))

        try:
            wb.save("Historial_Ventas.xlsx")
            messagebox.showinfo("Excel listo", "Se ha generado el archivo: Historial_Ventas.xlsx")
        except PermissionError:
            messagebox.showerror("Error", "Cierra el archivo Excel antes de exportar.")
        except ImportError as e:
            messagebox.showerror("Error", str(e))

    def limpiar_filtros():
        ei.delete(0, 'end')
        ef.delete(0, 'end')
        entry_id.delete(0, 'end')
        ec.delete(0, 'end')
        entry_precio.delete(0, 'end')
        cargar()

    # --- BOTONES ---
    btn_frame = ttk.Frame(root)
    btn_frame.pack(pady=10)

    ttk.Button(btn_frame, text="🔍 Buscar", command=cargar, width=15).grid(row=0, column=0, padx=5)
    ttk.Button(btn_frame, text="🧹 Limpiar Filtros", command=limpiar_filtros, width=15).grid(row=0, column=1, padx=5)
    ttk.Button(btn_frame, text="📊 Exportar Excel", command=exportar_excel, width=15).grid(row=0, column=2, padx=5)
    ttk.Button(btn_frame, text="🔙 Volver al Menú", command=lambda: volver_menu(root), width=20).grid(row=0, column=3, padx=5)

    # Cargar datos al iniciar
    cargar()
    root.mainloop()

def volver_menu(r):
    r.destroy()
    from menu_principal import abrir_menu_principal
    abrir_menu_principal()