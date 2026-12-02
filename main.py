"""Menú principal del SGA - Sistema de Gestión Académica."""
from modelos.estudiante import Estudiante
from modelos.docente import Docente
from modelos.curso import Curso
from servicios.estudiante_repositorio import EstudianteRepositorio
from servicios.docente_repositorio import DocenteRepositorio
from servicios.curso_repositorio import CursoRepositorio
from servicios.matricula_repositorio import MatriculaRepositorio

estudiantes = EstudianteRepositorio()
docentes = DocenteRepositorio()
cursos = CursoRepositorio()
matriculas = MatriculaRepositorio()


def pedir(texto):
    """Pide un dato por teclado."""
    return input(texto).strip()


def menu_estudiantes():
    """Registrar y listar estudiantes."""
    print("\n1. Registrar estudiante\n2. Listar estudiantes\n3. Buscar por ID")
    op = pedir("Opción: ")
    if op == "1":
        est = Estudiante(pedir("ID: "), pedir("Nombre: "), pedir("Email: "),
                         pedir("Código: "), pedir("Programa: "))
        estudiantes.guardar(est)
        print("Estudiante guardado.")
    elif op == "2":
        for est in estudiantes.listar_todos():
            print(est.mostrar_info())
    elif op == "3":
        est = estudiantes.buscar_por_id(pedir("ID: "))
        print(est.mostrar_info() if est else "No encontrado.")


def menu_cursos():
    """Registrar docentes y cursos."""
    print("\n1. Registrar docente\n2. Crear curso\n3. Listar cursos")
    op = pedir("Opción: ")
    if op == "1":
        doc = Docente(pedir("ID: "), pedir("Nombre: "), pedir("Email: "),
                      pedir("Especialidad: "), pedir("Título: "))
        docentes.guardar(doc)
        print("Docente guardado.")
    elif op == "2":
        curso = Curso(pedir("Código: "), pedir("Nombre: "),
                      int(pedir("Créditos: ")), int(pedir("Cupo máximo: ")))
        id_doc = pedir("ID del docente (Enter para ninguno): ")
        if id_doc:
            doc = docentes.buscar_por_id(id_doc)
            if not doc:
                raise ValueError("El docente no existe")
            curso.asignar_docente(doc)
        cursos.guardar(curso)
        print("Curso guardado.")
    elif op == "3":
        for curso in cursos.listar_todos():
            print(curso.mostrar_info())


def menu_matriculas():
    """Matricular y calificar."""
    print("\n1. Matricular estudiante\n2. Agregar calificación")
    op = pedir("Opción: ")
    if op == "1":
        id_mat = matriculas.guardar(pedir("ID estudiante: "), pedir("Código curso: "))
        print(f"Matrícula creada con id {id_mat}.")
    elif op == "2":
        matriculas.agregar_calificacion(int(pedir("ID matrícula: ")),
                                        pedir("Actividad: "),
                                        float(pedir("Nota (0.0 a 5.0): ")))
        print("Calificación guardada.")


def menu_reportes():
    """Muestra matrículas con su promedio."""
    print("\n--- Reporte de matrículas ---")
    for id_mat, est, curso, prom in matriculas.listar_todas():
        print(f"#{id_mat} {est} | {curso} | Promedio: {float(prom):.2f}")


def main():
    """Bucle principal del menú."""
    acciones = {"1": menu_estudiantes, "2": menu_cursos,
                "3": menu_matriculas, "4": menu_reportes}
    while True:
        print("\n=== SGA - Sistema de Gestión Académica ===")
        print("1. Estudiantes\n2. Cursos\n3. Matrículas\n4. Reportes\n5. Salir")
        opcion = pedir("Opción: ")
        if opcion == "5":
            print("Hasta pronto.")
            break
        try:
            if opcion in acciones:
                acciones[opcion]()
            else:
                print("Opción no válida.")
        except (ValueError, ConnectionError) as error:
            print(f"Error: {error}")
        except Exception as error:  # pylint: disable=broad-exception-caught
            print(f"Error inesperado: {error}")


if __name__ == "__main__":
    main()
