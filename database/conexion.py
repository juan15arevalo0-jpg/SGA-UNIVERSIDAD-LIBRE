"""Conexión centralizada a MySQL."""
import mysql.connector
from mysql.connector import Error

# Cambia la contraseña por la de tu MySQL. No subas credenciales reales a GitHub.
CONFIG_BD = {
    "host": "localhost",
    "user": "root",
    "password": "root",
    "database": "sga_universidad",
    "charset": "utf8mb4",
}


def obtener_conexion():
    """Devuelve una conexión a la base de datos sga_universidad."""
    try:
        return mysql.connector.connect(**CONFIG_BD)
    except Error as error:
        raise ConnectionError(f"No se pudo conectar: {error}") from error
