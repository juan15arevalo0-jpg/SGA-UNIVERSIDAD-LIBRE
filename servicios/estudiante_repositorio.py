"""Repositorio MySQL de estudiantes."""
from database.conexion import obtener_conexion
from modelos.estudiante import Estudiante


class EstudianteRepositorio:
    """CRUD de estudiantes. El modelo no conoce SQL."""

    def guardar(self, est: Estudiante) -> None:
        """Inserta un estudiante."""
        sql = "INSERT INTO estudiantes VALUES (%s,%s,%s,%s,%s)"
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(sql, (est.get_id(), est.get_nombre(), est.get_email(),
                                  est.get_codigo(), est.get_programa()))
            con.commit()

    def buscar_por_id(self, id_est: str):
        """Busca un estudiante por ID (o None)."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT * FROM estudiantes WHERE id = %s", (id_est,))
                fila = cur.fetchone()
        return Estudiante(*fila) if fila else None

    def listar_todos(self) -> list:
        """Lista todos los estudiantes."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT * FROM estudiantes ORDER BY nombre")
                filas = cur.fetchall()
        return [Estudiante(*f) for f in filas]

    def eliminar(self, id_est: str) -> None:
        """Elimina un estudiante por ID."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("DELETE FROM estudiantes WHERE id = %s", (id_est,))
            con.commit()
