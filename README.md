# SGA — Sistema de Gestión Académica

Proyecto final de Programación I — Universidad Libre, Seccional Pereira.
Programa de consola en Python con MySQL para gestionar estudiantes, docentes, cursos y matrículas.

## Integrantes
- Juanita Jaramillo
- Sofia Montoya
- Juan David Arevalo

## Requisitos
- Python 3.10+
- MySQL Server y MySQL Workbench

## Instalación
```bash
pip install mysql-connector-python pytest pylint
```
1. Abre MySQL Workbench y ejecuta `database/sga_universidad.sql`.
2. Si tu contraseña de MySQL no es `root`, cámbiala en `database/conexion.py`.

## Uso
```bash
python main.py            # ejecutar el sistema
pytest pruebas/ -v        # ejecutar pruebas
pylint modelos/           # calidad de código
```

## Estructura
- `modelos/`: Persona, Estudiante, Docente, Curso, Matricula, Calificacion
- `servicios/`: gestores y repositorios MySQL
- `database/`: script SQL y conexión
- `pruebas/`: pruebas con pytest
- `diagramas/`: diagrama UML

## Relaciones
- **Asociación:** Curso — Docente
- **Agregación:** GestorEstudiantes — Estudiante
- **Composición:** Matricula — Calificacion
