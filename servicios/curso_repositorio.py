"""Repositorio MySQL de cursos."""
from database.conexion import obtener_conexion
from modelos.curso import Curso
from servicios.docente_repositorio import DocenteRepositorio


class CursoRepositorio:
    """CRUD de cursos."""

    def guardar(self, curso: Curso) -> None:
        """Inserta un curso (con su docente, si tiene)."""
        docente = curso.get_docente()
        sql = "INSERT INTO cursos VALUES (%s,%s,%s,%s,%s)"
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(sql, (curso.get_codigo(), curso.get_nombre(),
                                  curso.get_creditos(), curso.get_cupo_maximo(),
                                  docente.get_id() if docente else None))
            con.commit()

    def _armar(self, fila) -> Curso:
        """Convierte una fila de la BD en un objeto Curso."""
        curso = Curso(fila[0], fila[1], fila[2], fila[3])
        if fila[4]:
            docente = DocenteRepositorio().buscar_por_id(fila[4])
            if docente:
                curso.asignar_docente(docente)
        return curso

    def buscar_por_codigo(self, codigo: str):
        """Busca un curso por código (o None)."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT * FROM cursos WHERE codigo = %s", (codigo,))
                fila = cur.fetchone()
        return self._armar(fila) if fila else None

    def listar_todos(self) -> list:
        """Lista todos los cursos."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT * FROM cursos ORDER BY nombre")
                filas = cur.fetchall()
        return [self._armar(f) for f in filas]

    def eliminar(self, codigo: str) -> None:
        """Elimina un curso por código."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("DELETE FROM cursos WHERE codigo = %s", (codigo,))
            con.commit()
