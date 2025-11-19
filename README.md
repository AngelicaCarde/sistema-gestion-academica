# Sistema de Gestión Académica

Sistema web desarrollado con Django para administrar profesores, cursos, estudiantes e inscripciones.

## 🚀 Características

- ✅ CRUD completo para 4 modelos relacionados
- ✅ Panel de administración de Django
- ✅ Interfaz responsive con Bootstrap 5
- ✅ Validaciones y mensajes de error
- ✅ Relaciones ForeignKey y ManyToMany
- ✅ Templates con herencia (base.html)

## 📋 Modelos

1. **Profesor** - Gestión de profesores
2. **Curso** - Administración de cursos
3. **Estudiante** - Registro de estudiantes
4. **Inscripción** - Inscripciones de estudiantes a cursos

## 🛠️ Instalación

```bash
# Clonar el repositorio
git clone <URL_REPOSITORIO>
cd proyecto_final

# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate    # Windows

# Instalar dependencias
pip install django

# Aplicar migraciones
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Ejecutar servidor
python manage.py runserver
```

## 🌐 Acceso

- **Aplicación:** http://127.0.0.1:8000/
- **Admin:** http://127.0.0.1:8000/admin/

## 📚 Documentación

Consulta `DOCUMENTACION.md` para información detallada sobre:
- Diagrama de modelos
- Funcionalidades del sistema
- Estructura del proyecto
- Guía de uso

## 🎯 Tecnologías

- Python 3.x
- Django 5.2.8
- Bootstrap 5.3
- SQLite3

## 👤 Autor

Angélica Cárdenas

## 📄 Licencia

Proyecto Académico - Programación Web con Python y Django
