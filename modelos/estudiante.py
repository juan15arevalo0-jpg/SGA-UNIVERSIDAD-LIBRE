"""Clase Estudiante."""
from modelos.persona import Persona


class Estudiante(Persona):
    """Estudiante de la universidad."""

    def __init__(self, identificacion, nombre, email, codigo, programa=""):
        super().__init__(identificacion, nombre, email)
        self.__codigo = None
        self.__programa = programa
        self.set_codigo(codigo)

    def get_codigo(self):
        """Devuelve el código estudiantil."""
        return self.__codigo

    def set_codigo(self, codigo):
        """Valida y asigna el código."""
        if not codigo or not codigo.strip():
            raise ValueError("El código no puede estar vacío")
        self.__codigo = codigo.strip()

    def get_programa(self):
        """Devuelve el programa académico."""
        return self.__programa

    def set_programa(self, programa):
        """Asigna el programa académico."""
        self.__programa = programa

    def mostrar_info(self):
        return (f"[Estudiante] {self.get_nombre()} | ID: {self.get_id()} | "
                f"Código: {self.__codigo} | Programa: {self.__programa}")
