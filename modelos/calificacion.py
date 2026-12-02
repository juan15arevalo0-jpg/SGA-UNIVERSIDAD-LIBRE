"""Clase Calificacion."""


class Calificacion:
    """Nota de una actividad (0.0 a 5.0). Es parte de una Matricula."""

    def __init__(self, actividad, nota):
        self.__actividad = None
        self.__nota = None
        self.set_actividad(actividad)
        self.set_nota(nota)

    def get_actividad(self):
        """Devuelve el nombre de la actividad."""
        return self.__actividad

    def set_actividad(self, actividad):
        """Valida y asigna la actividad."""
        if not actividad or not actividad.strip():
            raise ValueError("La actividad no puede estar vacía")
        self.__actividad = actividad.strip()

    def get_nota(self):
        """Devuelve la nota."""
        return self.__nota

    def set_nota(self, nota):
        """Valida que la nota esté entre 0.0 y 5.0."""
        if not isinstance(nota, (int, float)) or not 0.0 <= nota <= 5.0:
            raise ValueError("La nota debe estar entre 0.0 y 5.0")
        self.__nota = float(nota)
