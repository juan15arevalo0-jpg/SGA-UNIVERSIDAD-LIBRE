"""Clase base abstracta Persona."""
from abc import ABC, abstractmethod


class Persona(ABC):
    """Representa a cualquier miembro de la universidad."""

    def __init__(self, identificacion, nombre, email):
        self.__identificacion = None
        self.__nombre = None
        self.__email = None
        self.set_identificacion(identificacion)
        self.set_nombre(nombre)
        self.set_email(email)

    def get_id(self):
        """Devuelve la identificación."""
        return self.__identificacion

    def set_identificacion(self, identificacion):
        """Valida y asigna la identificación."""
        if not str(identificacion).strip():
            raise ValueError("La identificación no puede estar vacía")
        self.__identificacion = str(identificacion).strip()

    def get_nombre(self):
        """Devuelve el nombre."""
        return self.__nombre

    def set_nombre(self, nombre):
        """Valida y asigna el nombre."""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self.__nombre = nombre.strip()

    def get_email(self):
        """Devuelve el email."""
        return self.__email

    def set_email(self, email):
        """Valida y asigna el email."""
        if not email or "@" not in email:
            raise ValueError("El email no es válido")
        self.__email = email.strip()

    @abstractmethod
    def mostrar_info(self):
        """Cada hijo muestra su información (polimorfismo)."""
