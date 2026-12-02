"""Clase Docente."""
from modelos.persona import Persona


class Docente(Persona):
    """Docente que dicta cursos (asociación 1 docente -> muchos cursos)."""

    def __init__(self, identificacion, nombre, email, especialidad="", titulo=""):
        super().__init__(identificacion, nombre, email)
        self.__especialidad = especialidad
        self.__titulo = titulo
        self.__cursos = []

    def get_especialidad(self):
        """Devuelve la especialidad."""
        return self.__especialidad

    def set_especialidad(self, especialidad):
        """Asigna la especialidad."""
        self.__especialidad = especialidad

    def get_titulo(self):
        """Devuelve el título."""
        return self.__titulo

    def set_titulo(self, titulo):
        """Asigna el título."""
        self.__titulo = titulo

    def get_cursos(self):
        """Devuelve la lista de cursos que dicta."""
        return list(self.__cursos)

    def agregar_curso(self, curso):
        """Agrega un curso a la lista del docente."""
        if curso not in self.__cursos:
            self.__cursos.append(curso)

    def mostrar_info(self):
        return (f"[Docente] {self.get_nombre()} | ID: {self.get_id()} | "
                f"Especialidad: {self.__especialidad} | Título: {self.__titulo}")
