"""Clase Curso."""


class Curso:
    """Curso de la universidad. Tiene un docente (asociación)."""

    def __init__(self, codigo, nombre, creditos=3, cupo_maximo=30):
        self.__codigo = None
        self.__nombre = None
        self.__creditos = 3
        self.__cupo_maximo = 30
        self.__docente = None
        self.set_codigo(codigo)
        self.set_nombre(nombre)
        self.set_creditos(creditos)
        self.set_cupo_maximo(cupo_maximo)

    def get_codigo(self):
        """Devuelve el código."""
        return self.__codigo

    def set_codigo(self, codigo):
        """Valida y asigna el código."""
        if not codigo or not codigo.strip():
            raise ValueError("El código del curso no puede estar vacío")
        self.__codigo = codigo.strip()

    def get_nombre(self):
        """Devuelve el nombre."""
        return self.__nombre

    def set_nombre(self, nombre):
        """Valida y asigna el nombre."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del curso no puede estar vacío")
        self.__nombre = nombre.strip()

    def get_creditos(self):
        """Devuelve los créditos."""
        return self.__creditos

    def set_creditos(self, creditos):
        """Valida y asigna los créditos."""
        if int(creditos) <= 0:
            raise ValueError("Los créditos deben ser mayores a 0")
        self.__creditos = int(creditos)

    def get_cupo_maximo(self):
        """Devuelve el cupo máximo."""
        return self.__cupo_maximo

    def set_cupo_maximo(self, cupo):
        """Valida y asigna el cupo máximo."""
        if int(cupo) <= 0:
            raise ValueError("El cupo debe ser mayor a 0")
        self.__cupo_maximo = int(cupo)

    def get_docente(self):
        """Devuelve el docente asignado (o None)."""
        return self.__docente

    def asignar_docente(self, docente):
        """Asocia un docente al curso y el curso al docente."""
        self.__docente = docente
        docente.agregar_curso(self)

    def mostrar_info(self):
        """Texto con la información del curso."""
        docente = self.__docente.get_nombre() if self.__docente else "Sin docente"
        return (f"[Curso] {self.__codigo} - {self.__nombre} | "
                f"Créditos: {self.__creditos} | Cupo: {self.__cupo_maximo} | "
                f"Docente: {docente}")
