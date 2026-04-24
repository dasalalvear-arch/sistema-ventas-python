import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from Conexiondb import crear_conexion
def centrar_ventana(root, ancho_ventana, alto_ventana):
    ancho_pantalla = root.winfo_screenwidth()
    alto_pantalla = root.winfo_screenheight()
    x = int((ancho_pantalla / 2) - (ancho_ventana / 2))
    y = int((alto_pantalla / 2) - (alto_ventana / 2))
    root.geometry(f'{ancho_ventana}x{alto_ventana}+{x}+{y}')
def abrir_ventas(root_menu):
    # Ocultar el menú principal
    root_menu.withdraw()
    ventana = tk.Toplevel()
    ventana.title("Gestión de Ventas - Flores Marsela")
    # Nuevo tamaño de ventana
    centrar_ventana(ventana, 1200, 800)
    ventana.configure(bg="#FFE6F0")

    # ====== ESTILOS ======
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("TButton",
                    font=("Arial", 12, "bold"),
                    background="#F48FB1",
                    foreground="white",
                    padding=6)
    style.map("TButton", background=[("active", "#EC407A")])

    style.configure("Treeview",
                    background="#FFF0F5",
                    foreground="black",
                    rowheight=25,
                    fieldbackground="#FFF0F5")
    style.map("Treeview", background=[("selected", "#F8BBD0")])

    # Variables de coordenadas base
    # Mover el contenido principal a la derecha para centrarlo mejor
    X_BASE_LABEL = 350
    X_BASE_ENTRY = 500
    X_BASE_LABEL_RIGHT = 750
    X_BASE_ENTRY_RIGHT = 820

    # ===== PANEL LATERAL ======
    # Mantenemos el panel lateral para el color
    sidebar = tk.Frame(ventana, bg="#FFCCE5", width=200) # Un poco más ancho
    sidebar.pack(side="left", fill="y")

    tk.Label(sidebar, text="🌸 Flores Marsela 🌸",
             bg="#FFCCE5", font=("Arial", 14, "bold")).pack(pady=30)

    ttk.Button(sidebar, text="Volver al menú",
               command=lambda: volver_al_menu(ventana, root_menu)).pack(pady=10)

    # ===== TITULO =====
    tk.Label(ventana, text="Gestión de Ventas", bg="#FFE6F0",
             fg="#AD1457", font=("Arial", 24, "bold")).place(x=550, y=30) # Centrado

    # ===== CAMPOS DE DATOS DEL CLIENTE =====
    Y_ROW1 = 80
    tk.Label(ventana, text="Nombre del Cliente:", bg="#FFE6F0", font=("Arial", 10, "bold")).place(x=X_BASE_LABEL, y=Y_ROW1)
    entry_nombre = tk.Entry(ventana, width=40, font=("Arial", 10, "normal"))
    entry_nombre.place(x=X_BASE_ENTRY, y=Y_ROW1)

    Y_ROW2 = Y_ROW1 + 35
    tk.Label(ventana, text="Dirección:", bg="#FFE6F0", font=("Arial", 10, "bold")).place(x=X_BASE_LABEL, y=Y_ROW2)
    entry_direccion = tk.Entry(ventana, width=40, font=("Arial", 10, "normal"))
    entry_direccion.place(x=X_BASE_ENTRY, y=Y_ROW2)

    Y_ROW3 = Y_ROW2 + 35
    tk.Label(ventana, text="Numero de Contacto:", bg="#FFE6F0", font=("Arial", 10, "bold")).place(x=X_BASE_LABEL, y=Y_ROW3)
    entry_Telefono = tk.Entry(ventana, width=40, font=("Arial", 10, "normal"))
    entry_Telefono.place(x=X_BASE_ENTRY, y=Y_ROW3)
    
    # --- FECHA FIJA (MOVIDA A LA DERECHA) ---
    tk.Label(ventana, text="Fecha:", bg="#FFE6F0", font=("Arial", 10, "bold")).place(x=X_BASE_LABEL_RIGHT + 45, y=Y_ROW2)
    fecha_hoy = datetime.now().strftime("%d/%m/%Y")
    entry_fecha = tk.Entry(ventana, width=10, fg="black", bg="#F8BBD0", font=("Arial", 10, "normal"))
    entry_fecha.insert(0, fecha_hoy)
    entry_fecha.config(state="readonly")
    entry_fecha.place(x=X_BASE_ENTRY_RIGHT + 45, y=Y_ROW2)

    # --- SECCIÓN PRODUCTO Y STOCK ---
    Y_ROW3 = Y_ROW2 + 65
    tk.Label(ventana, text="Producto:", bg="#FFE6F0", font=("Arial", 10, "bold")).place(x=X_BASE_LABEL, y=Y_ROW3)

    # Cargar productos reales (lógica existente)
    conexion = crear_conexion()
    productos = []
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT Name_Tipo FROM Producto")
        productos = [row[0] for row in cursor.fetchall()]
        conexion.close()

    combo_producto = ttk.Combobox(ventana, values=productos, width=30, state="readonly")
    combo_producto.place(x=X_BASE_ENTRY, y=Y_ROW3)

    # Etiqueta para mostrar el Stock
    Y_STOCK = Y_ROW3 + 30
    label_stock = tk.Label(ventana, text="Stock: -", bg="#FFE6F0", fg="#880E4F", font=("Arial", 12, "bold"))
    label_stock.place(x=X_BASE_ENTRY - 5, y=Y_STOCK)

    tk.Label(ventana, text="Cantidad:", bg="#FFE6F0",font=("Arial", 10, "bold")).place(x=X_BASE_LABEL_RIGHT + 45, y=Y_ROW3)
    entry_cantidad = tk.Entry(ventana, width=10, font=("Arial", 10, "normal"))
    entry_cantidad.place(x=X_BASE_ENTRY_RIGHT + 45, y=Y_ROW3)


    # ===== TABLA (CARRITO) =====
    Y_TABLA = 250
    X_TABLA = 350 # Posición inicial de la tabla

    # Aumentamos el ancho de las columnas para ocupar la nueva ventana
    columnas = ("nombre", "direccion", "producto", "cantidad", "precio")
    tabla = ttk.Treeview(ventana, columns=columnas, show="headings", height=15)

    tabla.heading("nombre", text="Cliente")
    tabla.heading("direccion", text="Dirección")
    tabla.heading("producto", text="Producto")
    tabla.heading("cantidad", text="Cantidad")
    tabla.heading("precio", text="Subtotal ($)")

    tabla.column("nombre", width=180) # Más ancho
    tabla.column("direccion", width=250) # Más ancho
    tabla.column("producto", width=180) # Más ancho
    tabla.column("cantidad", width=80, anchor="center")
    tabla.column("precio", width=120, anchor="e")

    # Calculamos el ancho total de la tabla (810px) y la centramos
    ANCHO_TABLA = 810
    tabla.place(x=X_TABLA, y=Y_TABLA, width=ANCHO_TABLA)

    scrollbar = ttk.Scrollbar(ventana, orient="vertical", command=tabla.yview)
    tabla.configure(yscroll=scrollbar.set)
    # Posicionamos el scrollbar justo al lado de la tabla
    scrollbar.place(x=X_TABLA + ANCHO_TABLA, y=Y_TABLA, height=tabla.winfo_reqheight())

    # ===== TOTAL =====
    Y_TOTAL = Y_TABLA + tabla.winfo_reqheight() + 20
    X_TOTAL_LABEL = X_TABLA + ANCHO_TABLA - 250
    X_TOTAL_ENTRY = X_TOTAL_LABEL + 80

    tk.Label(ventana, text="Total:", bg="#FFE6F0",
             font=("Arial", 14, "bold")).place(x=X_TOTAL_LABEL, y=Y_TOTAL)

    total_entry = tk.Entry(ventana, width=15, state="readonly",
                           justify="right", font=("Arial", 12, "bold"))
    total_entry.place(x=X_TOTAL_ENTRY, y=Y_TOTAL)

    # ===== VARIABLES Y FUNCIONES (MANTENIDAS) =====
    total = 0
    carrito = []
    
    def actualizar_total():
        nonlocal total
        total_entry.config(state="normal")
        total_entry.delete(0, tk.END)
        # Formatear el total con comas de miles
        total_entry.insert(0, f"${total:,.0f}") 
        total_entry.config(state="readonly")

    def actualizar_stock_visual(event):
        """Busca el stock en la BD cuando se selecciona un producto"""
        nombre_prod = combo_producto.get()
        if not nombre_prod:
            label_stock.config(text="Stock: -", fg="#880E4F")
            return
            
        conn = crear_conexion()
        if conn:
            cur = conn.cursor()
            query = """
                SELECT I.Stock 
                FROM Inventario I
                INNER JOIN Producto P ON I.Producto_IDProducto = P.IDProducto
                WHERE P.Name_Tipo = %s
                LIMIT 1
            """
            cur.execute(query, (nombre_prod,))
            res = cur.fetchone()
            conn.close()
            
            if res:
                stock_actual = res[0]
                label_stock.config(text=f"Stock disponible: {stock_actual}")
                if stock_actual < 5:
                    label_stock.config(fg="red")
                else:
                    label_stock.config(fg="#880E4F")
            else:
                label_stock.config(text="Stock: No encontrado", fg="red")

    combo_producto.bind("<<ComboboxSelected>>", actualizar_stock_visual)

    def agregar_articulo():
        nonlocal total
        nombre = entry_nombre.get().strip()
        direccion = entry_direccion.get().strip()
        producto = combo_producto.get()
        cantidad = entry_cantidad.get().strip()

        if not (nombre and direccion and producto and cantidad.isdigit()):
            messagebox.showwarning("Datos inválidos", "Completa todos los campos correctamente.")
            return

        cantidad = int(cantidad)
        
        # Validación de stock
        current_stock_text = label_stock.cget("text")
        if "disponible" in current_stock_text:
            try:
                stock_val = int(current_stock_text.split(": ")[1])
                if cantidad > stock_val:
                    messagebox.showwarning("Stock Insuficiente", f"Solo quedan {stock_val} unidades.")
                    return
            except ImportError:
                pass 

        precio_unitario = 3000  # Precio temporal fijo (ajustar si tienes tabla de precios)
        subtotal = cantidad * precio_unitario

        total += subtotal
        carrito.append((nombre, direccion, producto, cantidad, subtotal))

        tabla.insert("", "end", values=(nombre, direccion, producto, cantidad, subtotal))
        actualizar_total()

    def eliminar_articulo():
        nonlocal total
        seleccion = tabla.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Selecciona un artículo.")
            return

        for item in seleccion:
            valores = tabla.item(item, "values")
            subtotal = int(valores[4])
            total -= subtotal
            tabla.delete(item)

        actualizar_total()

    def limpiar_todo():
        nonlocal total
        total = 0
        tabla.delete(*tabla.get_children())
        actualizar_total()
        entry_nombre.delete(0, tk.END)
        entry_direccion.delete(0, tk.END)
        combo_producto.set("")
        entry_cantidad.delete(0, tk.END)
        label_stock.config(text="Stock: -", fg="#880E4F")

    def confirmar_venta():
        nonlocal total

        if not tabla.get_children():
            messagebox.showwarning("Sin datos", "No hay artículos en la venta.")
            return

        try:
            conn = crear_conexion()
            cursor = conn.cursor()
            conn.start_transaction()

            for item in tabla.get_children():

                nombre, direccion, product_name, cantidad, precio = tabla.item(item, "values")
                cantidad = int(cantidad)
                precio = float(precio)

                # 1) Buscar o crear cliente
                cursor.execute("SELECT IDCliente FROM Cliente WHERE Name = %s LIMIT 1", (nombre,))
                fila = cursor.fetchone()

                if fila:
                    id_cliente = fila[0]
                else:
                    cursor.execute(
                        "INSERT INTO Cliente (Name, Last_Name, Correo, Telefono) VALUES (%s, '', NULL, NULL)",
                        (nombre,)
                    )
                    id_cliente = cursor.lastrowid

                # 2) Producto
                cursor.execute("SELECT IDProducto FROM Producto WHERE Name_Tipo=%s LIMIT 1", (product_name,))
                fila_prod = cursor.fetchone()
                if not fila_prod:
                    conn.rollback()
                    messagebox.showerror("Producto", f"El producto '{product_name}' no existe.")
                    return
                id_producto = fila_prod[0]

                # 3) Inventario
                cursor.execute("""SELECT IDInventario, Stock 
                                  FROM Inventario 
                                  WHERE Producto_IDProducto=%s LIMIT 1""",
                               (id_producto,))
                fila_inv = cursor.fetchone()

                if not fila_inv:
                    conn.rollback()
                    messagebox.showerror("Inventario",
                                         f"No existe inventario para '{product_name}'.")
                    return

                id_inventario, stock_actual = fila_inv

                if stock_actual < cantidad:
                    conn.rollback()
                    messagebox.showwarning("Stock insuficiente",
                                           f"Stock disponible para {product_name}: {stock_actual}")
                    return

                # 4) Crear pedido
                cursor.execute("""
                    INSERT INTO Pedido (Stock, Cantidad_Compra, Direccion, Costo_Adelantado, Costo_Final, Usuario_ID)
                    VALUES (%s, %s, %s, 0, %s, 1)
                """, (id_inventario, cantidad, direccion, precio))

                id_pedido = cursor.lastrowid

                # 5) Registrar venta - USAMOS NOW() DIRECTO EN SQL
                cursor.execute("""
                    INSERT INTO Venta (Costo, Cliente, Fecha, Num_Pedido, Stock)
                    VALUES (%s, %s, NOW(), %s, %s)
                """, (precio, id_cliente, id_pedido, id_inventario))

                # 6) Actualizar inventario
                cursor.execute("UPDATE Inventario SET Stock = %s WHERE IDInventario = %s",
                               (stock_actual - cantidad, id_inventario))

            conn.commit()
            conn.close()
            messagebox.showinfo("Éxito", f"Venta registrada.\nTotal: ${total:,.0f}")
            limpiar_todo()

        except ImportError as e:
            conn.rollback()
            messagebox.showerror("Error", f"Fallo al confirmar venta: {str(e)}")

    # ===== BOTONES DE ACCIÓN =====
    Y_BOTONES = Y_TOTAL + 70
    X_BOTON_START = X_TABLA + 50
    
    # Usamos place para centrar los botones debajo del carrito
    ttk.Button(ventana, text="➕ Agregar producto",
               command=agregar_articulo, width=20).place(x=X_BOTON_START, y=Y_BOTONES)

    ttk.Button(ventana, text="🗑️ Eliminar artículo",
               command=eliminar_articulo, width=20).place(x=X_BOTON_START + 200, y=Y_BOTONES)

    ttk.Button(ventana, text="✅ Confirmar venta",
               command=confirmar_venta, width=20).place(x=X_BOTON_START + 400, y=Y_BOTONES)

    actualizar_total()

def volver_al_menu(ventana, root_menu):
    ventana.destroy()
    root_menu.deiconify()