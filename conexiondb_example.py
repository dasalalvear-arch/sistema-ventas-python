import mysql.connector

def conectar():
    conexion = mysql.connector.connect(
        host="localhost",
        user="TU_USUARIO",
        password="TU_CONTRASEÑA",
        database="NOMBRE_BASE_DE_DATOS"
    )
    return conexion
