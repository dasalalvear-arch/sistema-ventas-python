# Sistema de Ventas - Flores Marsela

Sistema de gestión de ventas e inventario desarrollado en Python con interfaz gráfica, orientado a pequeñas y medianas empresas del sector retail.

## Características principales

- **Gestión de inventario**: Control de stock de productos con alertas de bajo inventario
- **Registro de ventas**: Procesamiento de ventas directas con cálculo automático de totales
- **Control de costos**: Seguimiento de gastos operacionales y análisis de rentabilidad
- **Reportes en PDF**: Generación de reportes de ventas, inventario y análisis financiero
- **Visualización de datos**: Gráficos de ventas mensuales y estadísticas en tiempo real
- **Base de datos MySQL**: Persistencia confiable de información

## Tecnologías utilizadas

- Python 3.x
- MySQL
- Tkinter (interfaz gráfica)
- matplotlib (visualización de datos)
- reportlab / fpdf (generación de PDFs)

## Requisitos

- Python 3.8 o superior
- MySQL Server 5.7 o superior
- Librerías Python (ver `requirements.txt` si existe, o instalar manualmente)

## Instalación

1. Clona el repositorio:
```bash
   git clone https://github.com/dasalalvear-arch/sistema-ventas-python.git
   cd sistema-ventas-python
```

2. Configura la base de datos:
```bash
   mysql -u root -p < Base_de_Datos01.sql
```

3. Configura la conexión a la base de datos:
   - Copia `conexiondb_example.py` a `conexiondb.py`
   - Edita `conexiondb.py` con tus credenciales de MySQL

4. Ejecuta la aplicación:
```bash
   python Main.py
```

## Estructura del proyecto
FLORES MARSELA/
├── Main.py                 # Punto de entrada de la aplicación
├── login.py                # Sistema de autenticación
├── Ventas.py               # Módulo de ventas
├── compras.py              # Módulo de compras
├── historial_ventas.py     # Historial y reportes
├── analisis_reportes.py    # Análisis de datos y gráficos
├── menu_principal.py       # Interfaz principal
├── conexiondb.py           # Conexión a base de datos (no incluido, ver ejemplo)
├── conexiondb_example.py   # Plantilla de configuración
└── Base_de_Datos01.sql     # Script de creación de base de datos
## Funcionalidades del sistema

### Módulo de ventas
- Registro de ventas con selección de productos
- Cálculo automático de totales e impuestos
- Generación de comprobantes

### Módulo de inventario
- Alta, baja y modificación de productos
- Control de stock mínimo
- Alertas de reposición

### Módulo de reportes
- Reportes de ventas por período
- Análisis de productos más vendidos
- Gráficos de tendencias mensuales
- Exportación a PDF

## Autor

**David Alvear**  
Estudiante de Ingeniería Civil en Computación, UTEM  
Proyecto universitario desarrollado en equipo (dev principal)

## Notas

Este proyecto fue desarrollado como parte de un trabajo universitario. Las credenciales de base de datos no están incluidas por seguridad — utiliza el archivo de ejemplo para configurar tu propio entorno.
