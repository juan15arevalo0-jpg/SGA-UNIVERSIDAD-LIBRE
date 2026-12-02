"""GestorEstudiantes: agrega estudiantes (agregación)."""


class GestorEstudiantes:
    """Administra una lista de estudiantes."""

    def __init__(self):
        self.__estudiantes = []

    def registrar(self, estudiante):
        """Registra un estudiante si su ID no existe."""
        if self.buscar(estudiante.get_id()):
            raise ValueError("Ya existe un estudiante con ese ID")
        self.__estudiantes.append(estudiante)

    def buscar(self, identificacion):
        """Busca un estudiante por ID."""
        for est in self.__estudiantes:
            if est.get_id() == identificacion:
                return est
        return None

    def listar(self):
        """Devuelve todos los estudiantes."""
        return list(self.__estudiantes)
