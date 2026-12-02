"""Repositorio MySQL de matrículas y calificaciones."""
from database.conexion import obtener_conexion
from modelos.calificacion import Calificacion


class MatriculaRepositorio:
    """CRUD de matrículas y sus calificaciones."""

    def guardar(self, id_estudiante: str, codigo_curso: str) -> int:
        """Matricula un estudiante en un curso y devuelve el id."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("SELECT cupo_maximo FROM cursos WHERE codigo = %s",
                            (codigo_curso,))
                fila = cur.fetchone()
                if not fila:
                    raise ValueError("El curso no existe")
                cur.execute("SELECT COUNT(*) FROM matriculas WHERE curso_codigo = %s",
                            (codigo_curso,))
                if cur.fetchone()[0] >= fila[0]:
                    raise ValueError("El curso no tiene cupo")
                cur.execute("INSERT INTO matriculas (estudiante_id, curso_codigo) "
                            "VALUES (%s,%s)", (id_estudiante, codigo_curso))
                nuevo_id = cur.lastrowid
            con.commit()
        return nuevo_id

    def agregar_calificacion(self, id_matricula: int, actividad: str, nota: float):
        """Guarda una calificación (valida con la clase Calificacion)."""
        cal = Calificacion(actividad, nota)
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("INSERT INTO calificaciones (matricula_id, actividad, nota) "
                            "VALUES (%s,%s,%s)",
                            (id_matricula, cal.get_actividad(), cal.get_nota()))
            con.commit()

    def listar_todas(self) -> list:
        """Lista matrículas: (id, estudiante, curso, promedio)."""
        sql = ("SELECT m.id, e.nombre, c.nombre, COALESCE(AVG(k.nota), 0) "
               "FROM matriculas m "
               "JOIN estudiantes e ON e.id = m.estudiante_id "
               "JOIN cursos c ON c.codigo = m.curso_codigo "
               "LEFT JOIN calificaciones k ON k.matricula_id = m.id "
               "GROUP BY m.id, e.nombre, c.nombre ORDER BY m.id")
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute(sql)
                return cur.fetchall()

    def eliminar(self, id_matricula: int) -> None:
        """Elimina una matrícula (sus calificaciones se borran en cascada)."""
        with obtener_conexion() as con:
            with con.cursor() as cur:
                cur.execute("DELETE FROM matriculas WHERE id = %s", (id_matricula,))
            con.commit()
