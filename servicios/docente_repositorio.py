"""Repositorio MySQL de docentes."""
from database.conexion import obtener_conexion
from modelos.docente import Docente


class DocenteRepositorio:
    """CRUD de docentes."""

    def guardar(self, doc: Docente) -> None:
        """Inserta un docente."""
        sql = "INSERT INTO docentes VALUES (%s,%s,%s,%s,%s)"
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(sql, (doc.get_id(), doc.get_nombre(), doc.get_email(),
                                  doc.get_especialidad(), doc.get_titulo()))
            con.commit()

    def buscar_por_id(self, id_doc: str):
        """Busca un docente por ID (o None)."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT * FROM docentes WHERE id = %s", (id_doc,))
                fila = cur.fetchone()
        return Docente(*fila) if fila else None

    def listar_todos(self) -> list:
        """Lista todos los docentes."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT * FROM docentes ORDER BY nombre")
                filas = cur.fetchall()
        return [Docente(*f) for f in filas]

    def eliminar(self, id_doc: str) -> None:
        """Elimina un docente por ID."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("DELETE FROM docentes WHERE id = %s", (id_doc,))
            con.commit()
