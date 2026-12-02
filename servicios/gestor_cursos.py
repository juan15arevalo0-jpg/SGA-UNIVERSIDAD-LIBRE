"""GestorCursos: administra cursos y matrículas."""
from modelos.matricula import Matricula


class GestorCursos:
    """Administra cursos y matrículas en memoria."""

    def __init__(self):
        self.__cursos = []
        self.__matriculas = []

    def agregar_curso(self, curso):
        """Agrega un curso si el código no existe."""
        if self.buscar_curso(curso.get_codigo()):
            raise ValueError("Ya existe un curso con ese código")
        self.__cursos.append(curso)

    def buscar_curso(self, codigo):
        """Busca un curso por código."""
        for curso in self.__cursos:
            if curso.get_codigo() == codigo:
                return curso
        return None

    def listar_cursos(self):
        """Devuelve todos los cursos."""
        return list(self.__cursos)

    def matricular(self, estudiante, curso):
        """Matricula un estudiante respetando cupo y duplicados."""
        inscritos = [m for m in self.__matriculas if m.get_curso() is curso]
        if len(inscritos) >= curso.get_cupo_maximo():
            raise ValueError("El curso no tiene cupo")
        if any(m.get_estudiante() is estudiante for m in inscritos):
            raise ValueError("El estudiante ya está matriculado")
        matricula = Matricula(estudiante, curso)
        self.__matriculas.append(matricula)
        return matricula

    def listar_matriculas(self):
        """Devuelve todas las matrículas."""
        return list(self.__matriculas)
