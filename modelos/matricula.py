"""Clase Matricula."""
from modelos.calificacion import Calificacion


class Matricula:
    """Vincula Estudiante con Curso. Las calificaciones nacen y mueren aquí
    (composición)."""

    def __init__(self, estudiante, curso):
        self.__estudiante = estudiante
        self.__curso = curso
        self.__calificaciones = []

    def get_estudiante(self):
        """Devuelve el estudiante."""
        return self.__estudiante

    def get_curso(self):
        """Devuelve el curso."""
        return self.__curso

    def get_calificaciones(self):
        """Devuelve una copia de la lista de calificaciones."""
        return list(self.__calificaciones)

    def agregar_calificacion(self, actividad, nota):
        """Crea una Calificacion dentro de la matrícula."""
        self.__calificaciones.append(Calificacion(actividad, nota))

    def promedio(self):
        """Promedio de las notas (0.0 si no hay)."""
        if not self.__calificaciones:
            return 0.0
        total = sum(c.get_nota() for c in self.__calificaciones)
        return total / len(self.__calificaciones)
