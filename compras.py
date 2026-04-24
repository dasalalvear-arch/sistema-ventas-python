# compras.py

import tkinter as tk
from tkinter import ttk, messagebox
from Conexiondb import crear_conexion
def centrar_ventana(root, ancho_ventana, alto_ventana):
    ancho_pantalla = root.winfo_screenwidth()
    alto_pantalla = root.winfo_screenheight()
    x = int((ancho_pantalla / 2) - (ancho_ventana / 2))
    y = int((alto_pantalla / 2) - (alto_ventana / 2))
    root.geometry(f'{ancho_ventana}x{alto_ventana}+{x}+{y}')
# =======================================================
# 1. FUNCIÓN PRINCIPAL (SUB-MENÚ)
# =======================================================
def abrir_compras(prev_root=None):
    """Abre el sub-menú de gestión de compras e inventario."""
    if prev_root:
        prev_root.withdraw() # Ocultamos el menú principal

    root = tk.Tk()
    root.title("Gestión de Compras e Inventario")
    centrar_ventana(root, 1200, 800)
    root.resizable(False, False)
    root.configure(bg="#f0f0f0")

    # Título
    lbl_titulo = tk.Label(root, text="📦 GESTIÓN DE INSUMOS", font=("Arial", 22, "bold"), bg="#f0f0f0", fg="#333")
    lbl_titulo.pack(pady=30)

    # Estilo de botones
    btn_style = {"font": ("Arial", 18), "width": 30, "height": 4, "bg": "#ddd", "cursor": "hand2"}

    # --- BOTONES ---
    
    # 1. Agregar nuevo producto
    btn_new_prod = tk.Button(root, text="➕ Agregar Nuevo Producto", **btn_style, 
                             command=lambda: abrir_agregar_producto(root))
    btn_new_prod.pack(pady=20)

    # 2. Ingresar compras/insumos
    btn_ingresar = tk.Button(root, text="🛒 Ingresar Compras / Insumos", **btn_style,
                             command=lambda: abrir_registrar_compra(root))
    btn_ingresar.pack(pady=20)

    # 3. Ver Inventario
    btn_inv = tk.Button(root, text="📋 Ver Inventario", **btn_style,
                        command=lambda: abrir_ver_inventario(root))
    btn_inv.pack(pady=20)

    # 4. Volver al menú
    btn_volver = tk.Button(root, text="🔙 Volver al Menú Principal", font=("Arial", 17, "bold"), 
                           bg="#ffcccb", width=30, height=4, cursor="hand2",
                           command=lambda: volver_menu_principal(root, prev_root))
    btn_volver.pack(pady=20)

    root.mainloop()


# =======================================================
# 2. AGREGAR NUEVO PRODUCTO
# =======================================================
def abrir_agregar_producto(parent_root):
    parent_root.withdraw()
    
    win = tk.Toplevel()
    win.title("Agregar Nuevo Producto")
    centrar_ventana(win, 1200, 800)
    win.resizable(False, False)

    tk.Label(win, text="NUEVO PRODUCTO", font=("Arial", 30, "bold")).pack(pady=20)

    frame = ttk.Frame(win)
    frame.pack(pady=15)

    # Nombre
    tk.Label(frame, text="Nombre del Producto:",font=("Arial", 20)).grid(row=0, column=0, padx=10, pady=10, sticky="w")
    e_nombre = ttk.Entry(frame, width=30)
    e_nombre.grid(row=0, column=1, padx=10, pady=10)

    # Descripción
    tk.Label(frame, text="Descripción:",font=("Arial", 20)).grid(row=1, column=0, padx=10, pady=10, sticky="w")
    e_desc = ttk.Entry(frame, width=30)
    e_desc.grid(row=1, column=1, padx=10, pady=10)

    # Nota sobre ID
    tk.Label(win, text="(El ID se generará automáticamente)", fg="gray", font=("Arial", 20)).pack(pady=10)

    def guardar_producto():
        nombre = e_nombre.get().strip()
        desc = e_desc.get().strip()

        if not nombre:
            messagebox.showwarning("Faltan datos", "El nombre del producto es obligatorio.",font=("Arial", 20))
            return

        conn = crear_conexion()
        if not conn:
            return
        
        try:
            cur = conn.cursor()
            # 1. Insertar Producto
            query_prod = "INSERT INTO Producto (Name_Tipo, Descripcion) VALUES (%s, %s)"
            cur.execute(query_prod, (nombre, desc))
            id_nuevo = cur.lastrowid
            
            # 2. Crear entrada inicial en Inventario (Stock 0) para que aparezca en ventas
            # Si tu tabla Inventario requiere otros campos, ajusta aquí.
            query_inv = "INSERT INTO Inventario (Producto_IDProducto, Stock) VALUES (%s, 0)"
            cur.execute(query_inv, (id_nuevo,))
            
            conn.commit()
            messagebox.showinfo("Éxito", f"Producto '{nombre}' creado con ID: {id_nuevo}",font=("Arial", 20))
            win.destroy()
            parent_root.deiconify()
        except ImportError as e:
            conn.rollback()
            messagebox.showerror("Error SQL", str(e),font=("Arial", 20))
        finally:
            conn.close()

    ttk.Button(win, text="Guardar Producto", command=guardar_producto).pack(pady=25)
    ttk.Button(win, text="Cancelar", command=lambda: cerrar_ventana_secundaria(win, parent_root)).pack()


# =======================================================
# 3. INGRESAR COMPRAS (MODIFICADO)
# =======================================================
def abrir_registrar_compra(parent_root):
    parent_root.withdraw()

    win = tk.Toplevel()
    win.title("Registrar Compra de Insumos")
    centrar_ventana(win, 1200, 800) # Un poco más ancho para que quepa todo bien

    ttk.Label(win, text="🧾 REGISTRAR COMPRA / INSUMO", font=("Arial", 25, "bold")).pack(pady=30)

    frame = ttk.Frame(win)
    frame.pack(pady=10)

    # --- Cargar Productos para el Combobox ---
    conn = crear_conexion()
    mapa_productos = {} # Diccionario { "Rosa": 1, "Clavel": 2 }
    nombres_productos = []
    
    if conn:
        try:
            cur = conn.cursor()
            cur.execute("SELECT IDProducto, Name_Tipo FROM Producto")
            rows = cur.fetchall()
            for row in rows:
                p_id, p_name = row
                mapa_productos[p_name] = p_id
                nombres_productos.append(p_name)
            conn.close()
        except ImportError:
            pass

    # Proveedor
    ttk.Label(frame, text="Proveedor:",font=("Arial", 20)).grid(row=0, column=0, padx=5, pady=10, sticky="w")
    e_prov = ttk.Entry(frame, width=35, font=("Arial", 18))
    e_prov.grid(row=0, column=1, padx=5, columnspan=2, sticky="w")
    # Selección de Producto (Combobox)
    ttk.Label(frame, text="Producto:",font=("Arial", 20)).grid(row=1, column=0, padx=5, pady=10, sticky="w")
    combo_prod = ttk.Combobox(frame, values=nombres_productos, state="readonly", width=33, font=("Arial", 18))
    combo_prod.grid(row=1, column=1, padx=5, sticky="w")

    # ID Automático (Entry Readonly al lado)
    ttk.Label(frame, text="ID:",font=("Arial", 18)).grid(row=1, column=2, padx=5, sticky="e")
    e_id_auto = ttk.Entry(frame, width=10, state="readonly", font=("Arial", 18))
    e_id_auto.grid(row=1, column=3, padx=5)

    # Función para actualizar el ID cuando seleccionan nombre
    def al_seleccionar_producto(event):
        nombre = combo_prod.get()
        if nombre in mapa_productos:
            id_encontrado = mapa_productos[nombre]
            e_id_auto.config(state="normal")
            e_id_auto.delete(0, "end")
            e_id_auto.insert(0, str(id_encontrado))
            e_id_auto.config(state="readonly")

    combo_prod.bind("<<ComboboxSelected>>", al_seleccionar_producto)

    # Cantidad
    ttk.Label(frame, text="Cantidad:",font=("Arial", 20)).grid(row=2, column=0, padx=5, pady=10, sticky="w")
    e_cant = ttk.Entry(frame, width=10,font=("Arial", 18))
    e_cant.grid(row=2, column=1, padx=5, sticky="w")

    # Monto Total
    ttk.Label(frame, text="Monto Total ($):",font=("Arial", 20)).grid(row=3, column=0, padx=5, pady=10, sticky="w")
    e_monto = ttk.Entry(frame, width=15,font=("Arial", 18))
    e_monto.grid(row=3, column=1, padx=5, sticky="w")

    # Tipo
    ttk.Label(frame, text="Tipo Compra:",font=("Arial", 20)).grid(row=4, column=0, padx=5, pady=10, sticky="w")
    combo_tipo = ttk.Combobox(frame, values=["fija", "extra"], state="readonly", width=25,font=("Arial", 18))
    combo_tipo.current(0)
    combo_tipo.grid(row=4, column=1, padx=5, sticky="w")

    def registrar_accion():
        prov = e_prov.get().strip()
        nombre_prod = combo_prod.get()
        cant = e_cant.get().strip()
        monto = e_monto.get().strip()
        tipo = combo_tipo.get()
        
        # El ID lo sacamos del entry (que ya se llenó automático)
        prod_id = e_id_auto.get()

        if not prov or not nombre_prod or not cant or not monto:
            messagebox.showwarning("Faltan datos", "Completa todos los campos.")
            return

        try:
            cant = int(cant)
            monto = float(monto)
            prod_id = int(prod_id)
        except ValueError:
            messagebox.showerror("Error", "Cantidad debe ser entero y Monto numérico.")
            return

        conn_reg = crear_conexion()
        cur_reg = conn_reg.cursor()

        query_compra = """
            INSERT INTO Compras (Proveedor, Producto_ID, Cantidad, Monto, Tipo)
            VALUES (%s, %s, %s, %s, %s);
        """

        try:
            # Registrar Compra
            cur_reg.execute(query_compra, (prov, prod_id, cant, monto, tipo))
            conn_reg.commit()
            
            # Actualizar Stock
            # Primero buscamos si existe inventario para ese producto
            cur_reg.execute("SELECT IDInventario, Stock FROM Inventario WHERE Producto_IDProducto = %s", (prod_id,))
            row = cur_reg.fetchone()
            
            if row:
                id_inv, stock_actual = row
                nuevo_stock = stock_actual + cant
                cur_reg.execute("UPDATE Inventario SET Stock=%s WHERE IDInventario=%s", (nuevo_stock, id_inv))
                conn_reg.commit()
                msg_stock = f"Stock actualizado a {nuevo_stock}."
            else:
                # Si no existía inventario (raro si lo creamos al crear prod, pero por seguridad)
                cur_reg.execute("INSERT INTO Inventario (Producto_IDProducto, Stock) VALUES (%s, %s)", (prod_id, cant))
                conn_reg.commit()
                msg_stock = "Inventario inicializado."

            messagebox.showinfo("OK", f"Compra registrada correctamente.\n{msg_stock}")
            
            # Limpiar campos
            e_prov.delete(0, "end")
            e_cant.delete(0, "end")
            e_monto.delete(0, "end")
            combo_prod.set("")
            e_id_auto.config(state="normal")
            e_id_auto.delete(0, "end")
            e_id_auto.config(state="readonly")

        except ImportError as e:
            conn_reg.rollback()
            messagebox.showerror("Error SQL", str(e))
        finally:
            conn_reg.close()

    # Botones de acción
    ttk.Button(win, text="Guardar Compra", command=registrar_accion, width=25).pack(pady=20)
    ttk.Button(win, text="Cancelar / Volver", command=lambda: cerrar_ventana_secundaria(win, parent_root)).pack()


# =======================================================
# 4. VER INVENTARIO
# =======================================================
def abrir_ver_inventario(parent_root):
    parent_root.withdraw()

    win = tk.Toplevel()
    win.title("Gestión de Inventario")
    centrar_ventana(win, 1200, 800)
    win.resizable(False, False)

    # Título
    ttk.Label(win, text="📦 GESTIÓN DE INVENTARIO", font=("Arial", 25, "bold")).pack(pady=30)

    # --- ÁREA DE BÚSQUEDA ---
    frame_search = ttk.Frame(win)
    frame_search.pack(fill="x", padx=20, pady=5)

    ttk.Label(frame_search, text="🔍 Buscar (Nombre o ID):",font=("Arial", 18)).pack(side="left", padx=5)
    e_search = ttk.Entry(frame_search, width=40)
    e_search.pack(side="left", padx=5)

    # --- TABLA (TREEVIEW) ---
    frame_table = ttk.Frame(win)
    frame_table.pack(fill="both", expand=True, padx=20, pady=10)

    # Agregamos una columna oculta 'ID_Prod' para poder actualizar la tabla Producto correctamente
    cols = ("ID_Inv", "Producto", "Stock", "Descripción", "ID_Prod") 
    tree = ttk.Treeview(frame_table, columns=cols, show="headings", height=15)
    
    tree.heading("ID_Inv", text="ID Inv")
    tree.heading("Producto", text="Nombre Producto")
    tree.heading("Stock", text="Stock")
    tree.heading("Descripción", text="Descripción")
    tree.heading("ID_Prod", text="ID Real") # Oculto visualmente, útil para lógica

    tree.column("ID_Inv", width=60, anchor="center")
    tree.column("Producto", width=200)
    tree.column("Stock", width=80, anchor="center")
    tree.column("Descripción", width=250)
    tree.column("ID_Prod", width=0, stretch=False) # Columna oculta (width 0)

    tree.pack(side="left", fill="both", expand=True)
    
    # Scrollbar
    scrollbar = ttk.Scrollbar(frame_table, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    # --- FUNCIÓN CARGAR DATOS (CON FILTRO) ---
    def cargar_datos(event=None):
        filtro = e_search.get().strip()
        
        # Limpiar tabla
        for i in tree.get_children():
            tree.delete(i)
        
        conn = crear_conexion()
        if conn:
            cur = conn.cursor()
            # Seleccionamos también el IDProducto (P.IDProducto) para poder editar nombres después
            query = """
                SELECT I.IDInventario, P.Name_Tipo, I.Stock, P.Descripcion, P.IDProducto
                FROM Inventario I
                INNER JOIN Producto P ON I.Producto_IDProducto = P.IDProducto
                WHERE P.Name_Tipo LIKE %s OR CAST(I.IDInventario AS CHAR) LIKE %s
                ORDER BY I.Stock ASC
            """
            # El % sirve para buscar coincidencias parciales (LIKE)
            param = f"%{filtro}%"
            cur.execute(query, (param, param))
            rows = cur.fetchall()
            
            for r in rows:
                tree.insert("", "end", values=r)
            conn.close()

    # Vincular la tecla "Enter" en el buscador para ejecutar la búsqueda
    e_search.bind("<Return>", cargar_datos)
    
    # Carga inicial
    cargar_datos()

    # --- FUNCIÓN EDITAR ---
    def editar_item():
        seleccion = tree.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Selecciona un producto de la lista para editar.")
            return

        item = tree.item(seleccion[0])
        datos = item['values'] 
        # datos = [ID_Inv, Nombre, Stock, Descripcion, ID_Prod]

        id_inv = datos[0]
        nombre_actual = datos[1]
        stock_actual = datos[2]
        desc_actual = datos[3]
        id_prod_real = datos[4]

        # Ventana Flotante de Edición
        top = tk.Toplevel(win)
        top.title(f"Editar Producto #{id_inv}")
        top.geometry("400x350")
        top.resizable(False, False)

        ttk.Label(top, text="✏️ EDITAR PRODUCTO", font=("Arial", 18, "bold")).pack(pady=20)

        # ID (Solo lectura)
        ttk.Label(top, text="ID Inventario (No editable):",font=("Arial", 18)).pack(anchor="w", padx=20)
        e_id = ttk.Entry(top, width=40)
        e_id.insert(0, id_inv)
        e_id.config(state="readonly") # Bloqueado
        e_id.pack(pady=5)

        # Nombre
        ttk.Label(top, text="Nombre Producto:", font=("Arial", 18)).pack(anchor="w", padx=20)
        e_nombre = ttk.Entry(top, width=40)
        e_nombre.insert(0, nombre_actual)
        e_nombre.pack(pady=5)

        # Stock
        ttk.Label(top, text="Stock:",font=("Arial", 18)).pack(anchor="w", padx=20)
        e_stock = ttk.Entry(top, width=40)
        e_stock.insert(0, stock_actual)
        e_stock.pack(pady=5)

        # Descripción
        ttk.Label(top, text="Descripción:",font=("Arial", 18)).pack(anchor="w", padx=20)
        e_desc = ttk.Entry(top, width=40)
        e_desc.insert(0, desc_actual)
        e_desc.pack(pady=5)

        def guardar_cambios():
            nuevo_nombre = e_nombre.get().strip()
            nueva_desc = e_desc.get().strip()
            nuevo_stock = e_stock.get().strip()

            if not nuevo_nombre or not nuevo_stock:
                messagebox.showwarning("Error", "Nombre y Stock no pueden estar vacíos")
                return

            try:
                nuevo_stock = int(nuevo_stock)
            except ValueError:
                messagebox.showerror("Error", "El stock debe ser un número entero.")
                return

            conn_upd = crear_conexion()
            if conn_upd:
                try:
                    cur_upd = conn_upd.cursor()
                    
                    # 1. Actualizar Stock en tabla INVENTARIO
                    cur_upd.execute("UPDATE Inventario SET Stock=%s WHERE IDInventario=%s", (nuevo_stock, id_inv))
                    
                    # 2. Actualizar Nombre y Descripción en tabla PRODUCTO
                    # Usamos id_prod_real que obtuvimos de la columna oculta
                    cur_upd.execute("UPDATE Producto SET Name_Tipo=%s, Descripcion=%s WHERE IDProducto=%s", 
                                    (nuevo_nombre, nueva_desc, id_prod_real))
                    
                    conn_upd.commit()
                    messagebox.showinfo("Éxito", "Producto actualizado correctamente.")
                    top.destroy()
                    cargar_datos() # Refrescar lista
                except Exception as e:
                    conn_upd.rollback()
                    messagebox.showerror("Error SQL", str(e))
                finally:
                    conn_upd.close()

        ttk.Button(top, text="💾 Guardar Cambios", command=guardar_cambios, font=("Arial", 18, "blond")).pack(pady=20)

    # Botones inferiores
    btn_frame = ttk.Frame(win)
    btn_frame.pack(pady=10)

    ttk.Button(btn_frame, text="🔍 Buscar / Refrescar", command=cargar_datos).pack(side="left", padx=5)
    ttk.Button(btn_frame, text="✏️ Editar Seleccionado", command=editar_item).pack(side="left", padx=5)
    ttk.Button(btn_frame, text="🔙 Volver", command=lambda: cerrar_ventana_secundaria(win, parent_root)).pack(side="left", padx=5)



# =======================================================
# UTILIDADES Y NAVEGACIÓN
# =======================================================

def cerrar_ventana_secundaria(current_win, parent_root):
    current_win.destroy()
    parent_root.deiconify() # Mostrar de nuevo el sub-menú

def volver_menu_principal(current_root, prev_root):
    current_root.destroy()
    if prev_root:
        prev_root.deiconify() # Mostrar el menú principal (menu_principal.py)
    else:
        # Fallback si se ejecutó directo
        try:
            from menu_principal import abrir_menu_principal
            abrir_menu_principal()
        except ImportError:
            pass

if __name__ == "__main__":
    abrir_compras()