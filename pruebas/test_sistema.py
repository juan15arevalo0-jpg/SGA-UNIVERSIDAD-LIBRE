"""Pruebas del SGA (no requieren MySQL)."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

# pylint: disable=wrong-import-position
from modelos.persona import Persona
from modelos.estudiante import Estudiante
from modelos.docente import Docente
from modelos.curso import Curso
from modelos.calificacion import Calificacion
from modelos.matricula import Matricula
from servicios.gestor_estudiantes import GestorEstudiantes


def crear_estudiante():
    """Estudiante de prueba."""
    return Estudiante("EST001", "Ana Ruiz", "ana@correo.com", "ING-SIS-01")


def test_estudiante_valido():
    assert crear_estudiante().get_nombre() == "Ana Ruiz"


def test_nombre_vacio_lanza_error():
    with pytest.raises(ValueError):
        Estudiante("EST002", "", "x@correo.com", "C1")


def test_persona_es_abstracta():
    with pytest.raises(TypeError):
        Persona("1", "Ana", "ana@correo.com")  # pylint: disable=abstract-class-instantiated


def test_calificacion_invalida():
    with pytest.raises(ValueError):
        Calificacion("Parcial", 6.0)


def test_promedio_correcto():
    mat = Matricula(crear_estudiante(), "IS-101")
    mat.agregar_calificacion("Parcial", 4.0)
    mat.agregar_calificacion("Final", 5.0)
    assert mat.promedio() == 4.5


def test_mostrar_info_polimorfismo():
    doc = Docente("DOC001", "Dr. Lopez", "lopez@correo.com", "POO")
    assert crear_estudiante().mostrar_info() != doc.mostrar_info()


def test_asociacion_curso_docente():
    doc = Docente("DOC001", "Dr. Lopez", "lopez@correo.com", "POO")
    curso = Curso("IS-101", "Programación I")
    curso.asignar_docente(doc)
    assert curso.get_docente() is doc
    assert curso in doc.get_cursos()


def test_gestor_no_permite_duplicados():
    gestor = GestorEstudiantes()
    gestor.registrar(crear_estudiante())
    with pytest.raises(ValueError):
        gestor.registrar(crear_estudiante())
