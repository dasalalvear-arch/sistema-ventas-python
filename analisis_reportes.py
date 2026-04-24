# análisis_reportes.py
import tkinter as tk
from datetime import datetime, timedelta
from tkinter import ttk, messagebox
from Conexiondb import crear_conexion
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

# variables globales para exportación PDF
meses = []
montos = []
def centrar_ventana(root, ancho_ventana, alto_ventana):
    ancho_pantalla = root.winfo_screenwidth()
    alto_pantalla = root.winfo_screenheight()
    x = int((ancho_pantalla / 2) - (ancho_ventana / 2))
    y = int((alto_pantalla / 2) - (alto_ventana / 2))
    root.geometry(f'{ancho_ventana}x{alto_ventana}+{x}+{y}')

def abrir_analisis_reportes(prev_root=None):
    if prev_root:
        prev_root.destroy()
        
    root = tk.Tk()
    root.title("Análisis y Reportes - Florería")
    centrar_ventana(root, 1200, 800)
    root.resizable(False, False)
    
    # ====== ESTILOS ======
    style = ttk.Style()
    style.theme_use("clam")
    
    ttk.Label(root, text="📊 ANÁLISIS DE VENTAS", font=("Arial", 18, "bold"), foreground="#880E4F").pack(pady=10)
    
    frame_filters = ttk.Frame(root)
    frame_filters.pack(pady=10)
    
    # ====== LOGICA PARAMÉTRICA ======
    ttk.Label(frame_filters, text="Seleccionar Período:").grid(row=0, column=0, padx=5)
    
    combo_periodo = ttk.Combobox(frame_filters, 
                                 values=["Mensual", "Trimestral", "Semestral", "Anual", "Todo"], 
                                 state="readonly", width=15)
    combo_periodo.current(3) # Por defecto "Anual"
    combo_periodo.grid(row=0, column=1, padx=5)
    
    graph_frame = ttk.Frame(root)
    graph_frame.pack(fill="both", expand=True, padx=20, pady=10)
    
    def calcular_fechas(periodo):
        """Retorna fecha_inicio y fecha_fin en formato string según la opción"""
        now = datetime.now()
        fecha_fin = now.strftime("%Y-%m-%d")
        fecha_inicio = "2000-01-01" # Default para 'Todo'

        if periodo == "Mensual":
            # Primer día del mes actual
            fi = now.replace(day=1)
            fecha_inicio = fi.strftime("%Y-%m-%d")
            
        elif periodo == "Trimestral":
            # Restamos aprox 90 días para obtener los ultimos 3 meses
            fi = now - timedelta(days=90)
            fi = fi.replace(day=1) # Ajustamos al inicio de ese mes
            fecha_inicio = fi.strftime("%Y-%m-%d")
            
        elif periodo == "Semestral":
            # Restamos aprox 180 días
            fi = now - timedelta(days=180)
            fi = fi.replace(day=1)
            fecha_inicio = fi.strftime("%Y-%m-%d")
            
        elif periodo == "Anual":
            # Primer día del año actual
            fi = now.replace(month=1, day=1)
            fecha_inicio = fi.strftime("%Y-%m-%d")
            
        elif periodo == "Todo":
            fecha_inicio = "2000-01-01"

        return fecha_inicio, fecha_fin

    def generar_reporte(event=None):
        global meses, montos
        
        seleccion = combo_periodo.get()
        fi, ff = calcular_fechas(seleccion)
        
        # Filtro SQL
        where_clause = f"WHERE Fecha BETWEEN '{fi}' AND '{ff}'"
        if seleccion == "Todo":
            where_clause = "" # Sin filtro, trae todo

        conn = crear_conexion()
        if not conn:
            return

        cur = conn.cursor()
        # Agrupamos por Mes (YYYY-MM)
        query = f"""
            SELECT DATE_FORMAT(Fecha, '%Y-%m') AS mes, SUM(Costo)
            FROM Venta
            {where_clause}
            GROUP BY mes
            ORDER BY mes ASC;
        """
        
        try:
            cur.execute(query)
            data = cur.fetchall()
        except Exception as e:
            messagebox.showerror("Error SQL", str(e))
            conn.close()
            return
        
        conn.close()
        
        # Procesar datos
        meses = [r[0] for r in data]
        montos = [float(r[1]) if r[1] else 0 for r in data]
        
        # Limpiar gráfico anterior
        for w in graph_frame.winfo_children():
            w.destroy()
        
        # ====== CREACIÓN DEL GRÁFICO DE BARRAS ======
        fig = Figure(figsize=(8, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        # Crear barras
        barras = ax.bar(meses, montos, color="#F48FB1", width=0.5)
        
        # Configuración del gráfico
        ax.set_title(f"Ventas - Vista {seleccion}", fontsize=12, fontweight='bold')
        ax.set_ylabel("Monto ($)", fontsize=10)
        ax.set_xlabel("Mes", fontsize=10)
        ax.grid(axis='y', linestyle='--', alpha=0.7)
        
        # Rotar etiquetas del eje X si hay muchos datos
        if len(meses) > 5:
            ax.set_xticklabels(meses, rotation=45, ha="right")
        
        # --- Agregar etiquetas de valor encima de las barras ---
        for barra in barras:
            height = barra.get_height()
            ax.annotate(f'${int(height):,}',
                        xy=(barra.get_x() + barra.get_width() / 2, height),
                        xytext=(0, 3),  # 3 points vertical offset
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=8)

        # Ajustar márgenes para que no se corten las etiquetas
        fig.tight_layout()

        # Renderizar en Tkinter
        canvas_widget = FigureCanvasTkAgg(fig, master=graph_frame)
        canvas_widget.draw()
        canvas_widget.get_tk_widget().pack(fill="both", expand=True)
    
    # Vincular el evento del combobox para regenerar el gráfico automáticamente
    combo_periodo.bind("<<ComboboxSelected>>", generar_reporte)
    
    def exportar_pdf():
        if not meses:
            messagebox.showwarning("Sin datos", "Genera un reporte primero.")
            return
        try:
            nombre_archivo = f"Reporte_Ventas_{combo_periodo.get()}.pdf"
            c = canvas.Canvas(nombre_archivo, pagesize=letter)
            c.setFont("Helvetica-Bold", 16)
            c.drawString(40, 750, f"Reporte de Ventas: {combo_periodo.get()}")
            
            c.setFont("Helvetica", 10)
            c.drawString(40, 730, f"Generado el: {datetime.now().strftime('%d/%m/%Y %H:%M')}")

            y = 700
            c.setFont("Helvetica-Bold", 12)
            c.drawString(60, y, "Mes")
            c.drawString(200, y, "Total Vendido")
            y -= 20
            c.line(40, y+15, 300, y+15) # Linea separadora
            
            c.setFont("Helvetica", 11)
            total_general = 0
            
            for m, t in zip(meses, montos):
                c.drawString(60, y, f"{m}")
                c.drawString(200, y, f"${t:,.2f}")
                total_general += t
                y -= 20
                if y < 50: # Nueva página si se acaba el espacio
                    c.showPage()
                    y = 750
            
            # Total Final
            y -= 10
            c.line(40, y+25, 300, y+25)
            c.setFont("Helvetica-Bold", 12)
            c.drawString(60, y, "TOTAL:")
            c.drawString(200, y, f"${total_general:,.2f}")

            c.save()
            messagebox.showinfo("PDF generado", f"Archivo creado: {nombre_archivo}")
        except Exception as e:
            messagebox.showerror("Error PDF", str(e))
    
    btn_frame = ttk.Frame(root)
    btn_frame.pack(pady=10)
    
    ttk.Button(btn_frame, text="Refrescar Gráfico", command=generar_reporte, width=20).grid(row=0, column=0, padx=5)
    ttk.Button(btn_frame, text="Exportar PDF", command=exportar_pdf, width=20).grid(row=0, column=1, padx=5)
    ttk.Button(btn_frame, text="Volver al Menú", command=lambda: volver_menu(root), width=20).grid(row=0, column=2, padx=5)
    
    # Generar el reporte inicial automáticamente
    generar_reporte()
    
    root.mainloop()

def volver_menu(r):
    r.destroy()
    from menu_principal import abrir_menu_principal
    abrir_menu_principal()