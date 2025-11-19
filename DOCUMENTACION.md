# Proyecto: Sistema de Gestión Académica
## Programación Web con Python y Django

---

## 1. Descripción General del Proyecto

### 1.1 Contexto
El **Sistema de Gestión Académica** es una aplicación web desarrollada con Django que permite administrar de manera integral los datos relacionados con la gestión educativa de una institución. El sistema facilita el control de profesores, cursos, estudiantes e inscripciones mediante una interfaz intuitiva y funcional.

### 1.2 Objetivo
Construir una aplicación web completa usando Python + Django que implemente operaciones CRUD (Crear, Leer, Actualizar, Eliminar) sobre un conjunto de modelos relacionados, utilizando formularios generados automáticamente con Django ModelForms.

### 1.3 Tecnologías Utilizadas
- **Backend:** Python 3.x, Django 5.2.8
- **Base de Datos:** SQLite3
- **Frontend:** HTML5, CSS3, Bootstrap 5.3
- **Control de Versiones:** Git

---

## 2. Diagrama de Modelos y Relaciones

### 2.1 Diagrama Entidad-Relación

```
┌─────────────────┐
│    Profesor     │
│─────────────────│
│ id (PK)         │
│ nombre          │
│ email           │
│ telefono        │
│ especialidad    │
│ fecha_contratacion│
│ activo          │
└────────┬────────┘
         │ 1
         │
         │ N
┌────────▼────────┐            ┌──────────────────┐
│      Curso      │            │    Estudiante    │
│─────────────────│            │──────────────────│
│ id (PK)         │            │ id (PK)          │
│ nombre          │            │ nombre           │
│ codigo          │            │ matricula        │
│ descripcion     │            │ email            │
│ creditos        │            │ telefono         │
│ nivel           │            │ fecha_nacimiento │
│ profesor (FK)   │            │ fecha_ingreso    │
│ cupo_maximo     │            │ activo           │
│ activo          │            └────────┬─────────┘
└────────┬────────┘                     │
         │                              │
         │ N                            │ N
         │    ┌──────────────────┐      │
         └────►   Inscripcion    ◄──────┘
              │──────────────────│
              │ id (PK)          │
              │ estudiante (FK)  │
              │ curso (FK)       │
              │ fecha_inscripcion│
              │ calificacion     │
              │ estado           │
              └──────────────────┘
```

### 2.2 Descripción de Modelos

#### 2.2.1 Modelo: Profesor
**Descripción:** Almacena información de los profesores de la institución.

**Campos:**
- `id` (Integer, PK): Identificador único
- `nombre` (CharField): Nombre completo del profesor
- `email` (EmailField): Correo electrónico único
- `telefono` (CharField): Número de teléfono
- `especialidad` (CharField): Área de especialización
- `fecha_contratacion` (DateField): Fecha de inicio laboral
- `activo` (BooleanField): Estado activo/inactivo

**Relaciones:**
- Uno a Muchos con Curso (Un profesor puede impartir múltiples cursos)

#### 2.2.2 Modelo: Curso
**Descripción:** Representa los cursos ofrecidos por la institución.

**Campos:**
- `id` (Integer, PK): Identificador único
- `nombre` (CharField): Nombre del curso
- `codigo` (CharField): Código único del curso
- `descripcion` (TextField): Descripción detallada
- `creditos` (IntegerField): Créditos académicos (1-10)
- `nivel` (CharField): Nivel del curso (Básico, Intermedio, Avanzado)
- `profesor` (ForeignKey): Profesor asignado
- `cupo_maximo` (IntegerField): Capacidad máxima de estudiantes
- `activo` (BooleanField): Estado activo/inactivo

**Relaciones:**
- Muchos a Uno con Profesor (Un curso es impartido por un profesor)
- Muchos a Muchos con Estudiante (a través de Inscripcion)

**Métodos:**
- `obtener_inscritos()`: Retorna el número de estudiantes inscritos activos
- `tiene_cupo()`: Verifica si hay cupo disponible

#### 2.2.3 Modelo: Estudiante
**Descripción:** Almacena información de los estudiantes.

**Campos:**
- `id` (Integer, PK): Identificador único
- `nombre` (CharField): Nombre completo
- `matricula` (CharField): Matrícula única
- `email` (EmailField): Correo electrónico único
- `telefono` (CharField): Número de teléfono
- `fecha_nacimiento` (DateField): Fecha de nacimiento
- `fecha_ingreso` (DateField): Fecha de ingreso a la institución
- `activo` (BooleanField): Estado activo/inactivo

**Relaciones:**
- Muchos a Muchos con Curso (a través de Inscripcion)

#### 2.2.4 Modelo: Inscripcion
**Descripción:** Modelo intermedio que relaciona estudiantes con cursos.

**Campos:**
- `id` (Integer, PK): Identificador único
- `estudiante` (ForeignKey): Estudiante inscrito
- `curso` (ForeignKey): Curso al que se inscribe
- `fecha_inscripcion` (DateField): Fecha de inscripción (auto)
- `calificacion` (DecimalField): Calificación obtenida (0-10, opcional)
- `estado` (CharField): Estado de la inscripción (Activa, Completada, Cancelada)

**Relaciones:**
- Muchos a Uno con Estudiante
- Muchos a Uno con Curso

**Restricciones:**
- `unique_together`: Un estudiante no puede inscribirse dos veces al mismo curso

**Métodos:**
- `aprobo()`: Retorna True si la calificación es >= 6.0

---

## 3. Funcionalidad del Sistema

### 3.1 Módulo de Profesores
**Funcionalidades:**
- ✅ **Crear:** Registro de nuevos profesores con validación de email único
- ✅ **Listar:** Vista de todos los profesores con filtros visuales por estado
- ✅ **Editar:** Actualización de información del profesor
- ✅ **Eliminar:** Eliminación con confirmación

**Características especiales:**
- Los cursos del profesor se reasignan a NULL al eliminar el profesor
- Validación de formato de correo electrónico
- Búsqueda y filtrado en el admin de Django

### 3.2 Módulo de Cursos
**Funcionalidades:**
- ✅ **Crear:** Registro de nuevos cursos con asignación de profesor
- ✅ **Listar:** Vista de cursos con información de cupo e inscritos
- ✅ **Editar:** Actualización de información del curso
- ✅ **Eliminar:** Eliminación con confirmación

**Características especiales:**
- Control de cupo máximo
- Validación de código único
- Tres niveles de dificultad (Básico, Intermedio, Avanzado)
- Visualización de estudiantes inscritos vs cupo disponible

### 3.3 Módulo de Estudiantes
**Funcionalidades:**
- ✅ **Crear:** Registro de nuevos estudiantes con matrícula única
- ✅ **Listar:** Vista de todos los estudiantes
- ✅ **Editar:** Actualización de información del estudiante
- ✅ **Eliminar:** Eliminación con confirmación

**Características especiales:**
- Validación de matrícula única
- Validación de correo electrónico único
- Cálculo automático de edad desde fecha de nacimiento

### 3.4 Módulo de Inscripciones
**Funcionalidades:**
- ✅ **Crear:** Inscripción de estudiantes a cursos con validación de cupo
- ✅ **Listar:** Vista de todas las inscripciones con estados
- ✅ **Editar:** Actualización de calificaciones y estados
- ✅ **Eliminar:** Eliminación de inscripciones

**Características especiales:**
- Validación de cupo disponible antes de inscribir
- No permite inscripciones duplicadas (estudiante + curso)
- Sistema de estados: Activa, Completada, Cancelada
- Registro automático de calificaciones
- Indicador visual de aprobación (>= 6.0)

### 3.5 Panel de Administración Django
El sistema incluye un panel de administración completo con:
- Todos los modelos registrados
- Búsqueda y filtrado avanzado
- Listado personalizado con campos relevantes
- Ordenamiento automático

---

## 4. Estructura del Proyecto

### 4.1 Estructura de Directorios
```
proyecto_final/
│
├── gestion_academica/          # Configuración del proyecto
│   ├── __init__.py
│   ├── settings.py             # Configuración general
│   ├── urls.py                 # URLs principales
│   ├── wsgi.py
│   └── asgi.py
│
├── estudiantes/                # Aplicación principal
│   ├── migrations/             # Migraciones de BD
│   ├── templates/
│   │   └── estudiantes/        # Templates HTML
│   │       ├── base.html       # Template base con Bootstrap
│   │       ├── home.html       # Página principal
│   │       ├── profesor_*.html # Templates de profesores
│   │       ├── curso_*.html    # Templates de cursos
│   │       ├── estudiante_*.html # Templates de estudiantes
│   │       └── inscripcion_*.html # Templates de inscripciones
│   │
│   ├── __init__.py
│   ├── admin.py                # Configuración del admin
│   ├── apps.py
│   ├── models.py               # Modelos de datos
│   ├── forms.py                # ModelForms
│   ├── views.py                # Vistas y lógica
│   ├── urls.py                 # URLs de la app
│   └── tests.py
│
├── venv/                       # Entorno virtual
├── db.sqlite3                  # Base de datos
├── manage.py                   # Utilidad de Django
└── README.md                   # Esta documentación
```

### 4.2 Archivos Clave

#### models.py
Contiene 4 modelos relacionados con validaciones y métodos personalizados.

#### forms.py
Define 4 ModelForms con widgets de Bootstrap y validaciones personalizadas.

#### views.py
Implementa 16 vistas function-based para operaciones CRUD completas:
- 4 vistas de listado
- 4 vistas de creación
- 4 vistas de edición
- 4 vistas de eliminación

#### urls.py
Organiza 17 rutas URL siguiendo patrones RESTful.

#### templates/
14 templates HTML que utilizan:
- Herencia de templates (`{% extends %}`)
- Bloques de contenido (`{% block %}`)
- Estructuras de control:
  - Condicionales `{% if %}`, `{% elif %}`, `{% else %}`
  - Bucles `{% for %}`
  - Filtros de template (`|date`, `|get_display`)

---

## 5. Características Técnicas Implementadas

### 5.1 Cumplimiento de Requerimientos

✅ **Uso de entorno virtual:** Proyecto configurado con venv

✅ **Proyecto Django configurado:** Estructura completa y funcional

✅ **Modelos registrados en admin.py:** 4 modelos con configuración personalizada

✅ **CRUD completo con ModelForms:** 
- 4 formularios ModelForm
- Validaciones personalizadas
- Estilos Bootstrap integrados

✅ **Estructuras de control (If, For, While):**
- Templates con múltiples `{% if %}` y `{% for %}`
- Validaciones condicionales en forms.py
- Métodos con lógica condicional en models.py

✅ **Templates con base.html:**
- Template base con navegación y diseño responsive
- 13 templates que heredan de base.html
- Sistema de bloques para contenido dinámico

✅ **Rutas organizadas:**
- URLs separadas por aplicación
- Nomenclatura consistente y RESTful
- Uso de `name` para referencias inversas

### 5.2 Buenas Prácticas Implementadas

1. **Separación de responsabilidades:**
   - Models: Lógica de datos
   - Forms: Validación y presentación
   - Views: Lógica de negocio
   - Templates: Presentación

2. **Código DRY (Don't Repeat Yourself):**
   - Template base reutilizable
   - Mensajes flash unificados
   - Formularios generados automáticamente

3. **Validaciones:**
   - Validaciones a nivel de modelo
   - Validaciones personalizadas en formularios
   - Mensajes de error descriptivos

4. **Seguridad:**
   - CSRF tokens en todos los formularios
   - Validación de datos de entrada
   - SQL injection prevención (ORM de Django)

5. **UX/UI:**
   - Interfaz responsive con Bootstrap 5
   - Mensajes de confirmación para eliminaciones
   - Feedback visual de acciones (mensajes flash)
   - Iconos descriptivos (Bootstrap Icons)

---

## 6. Guía de Instalación y Uso

### 6.1 Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (opcional, para clonar el repositorio)

### 6.2 Instalación Paso a Paso

```bash
# 1. Clonar el repositorio (o descargar el código)
git clone <URL_DEL_REPOSITORIO>
cd proyecto_final

# 2. Crear entorno virtual
python3 -m venv venv

# 3. Activar entorno virtual
# En macOS/Linux:
source venv/bin/activate
# En Windows:
venv\Scripts\activate

# 4. Instalar dependencias
pip install django

# 5. Aplicar migraciones
python manage.py migrate

# 6. Crear superusuario para el admin
python manage.py createsuperuser
# Seguir las instrucciones en pantalla

# 7. Ejecutar el servidor de desarrollo
python manage.py runserver

# 8. Abrir en el navegador
# http://127.0.0.1:8000/
```

### 6.3 Acceso al Sistema

**Panel de Usuario:**
- URL: http://127.0.0.1:8000/
- Permite acceso completo a las funcionalidades CRUD

**Panel de Administración:**
- URL: http://127.0.0.1:8000/admin/
- Requiere credenciales de superusuario
- Acceso a todas las tablas y configuraciones

### 6.4 Uso del Sistema

1. **Registrar Profesores:**
   - Navegar a "Profesores" → "Nuevo Profesor"
   - Completar el formulario y guardar

2. **Crear Cursos:**
   - Navegar a "Cursos" → "Nuevo Curso"
   - Asignar un profesor previamente registrado

3. **Registrar Estudiantes:**
   - Navegar a "Estudiantes" → "Nuevo Estudiante"
   - Proporcionar matrícula única

4. **Crear Inscripciones:**
   - Navegar a "Inscripciones" → "Nueva Inscripción"
   - Seleccionar estudiante y curso
   - El sistema valida automáticamente el cupo disponible

5. **Gestionar Calificaciones:**
   - Editar una inscripción existente
   - Agregar la calificación y cambiar estado a "Completada"

---

## 7. Ejemplos de Uso de Estructuras de Control

### 7.1 Uso de IF en Templates

```django
{% if profesor.activo %}
    <span class="badge bg-success">Activo</span>
{% else %}
    <span class="badge bg-secondary">Inactivo</span>
{% endif %}
```

```django
{% if curso.nivel == 'basico' %}
    <span class="badge bg-info">Básico</span>
{% elif curso.nivel == 'intermedio' %}
    <span class="badge bg-warning">Intermedio</span>
{% else %}
    <span class="badge bg-danger">Avanzado</span>
{% endif %}
```

### 7.2 Uso de FOR en Templates

```django
{% for profesor in profesores %}
    <tr>
        <td>{{ profesor.nombre }}</td>
        <td>{{ profesor.email }}</td>
        <td>{{ profesor.especialidad }}</td>
    </tr>
{% endfor %}
```

### 7.3 Uso de Estructuras en Python (views.py)

```python
# Ejemplo en vista de home
def home(request):
    total_profesores = Profesor.objects.filter(activo=True).count()
    total_cursos = Curso.objects.filter(activo=True).count()
    # ... más lógica
```

```python
# Ejemplo en modelo Curso
def tiene_cupo(self):
    return self.obtener_inscritos() < self.cupo_maximo
```

---

## 8. Pruebas y Validación

### 8.1 Pruebas Realizadas

✅ **CRUD Completo:**
- Crear, leer, actualizar y eliminar en todos los modelos
- Validaciones funcionando correctamente

✅ **Relaciones entre Modelos:**
- Integridad referencial mantenida
- Cascadas y SET_NULL funcionando

✅ **Validaciones:**
- Campos únicos (email, matrícula, código)
- Rangos numéricos (créditos, calificación)
- Validación de cupo en inscripciones

✅ **Navegación:**
- Todas las URLs funcionan correctamente
- Mensajes flash aparecen apropiadamente
- Botones de navegación operativos

### 8.2 Casos de Prueba

1. **Inscripción sin cupo:** ✅ Sistema rechaza con mensaje de error
2. **Email duplicado:** ✅ Validación previene duplicados
3. **Eliminación de profesor:** ✅ Cursos se actualizan correctamente
4. **Calificación fuera de rango:** ✅ Validación previene valores inválidos

---

## 9. Conclusiones

### 9.1 Objetivos Alcanzados

El proyecto cumple satisfactoriamente con todos los requerimientos:

1. ✅ Entorno virtual configurado y funcional
2. ✅ Proyecto Django correctamente estructurado
3. ✅ 4 modelos relacionados con ForeignKey y ManyToMany
4. ✅ CRUD completo implementado con ModelForms
5. ✅ Estructuras de control utilizadas extensivamente
6. ✅ Sistema de templates con herencia (base.html)
7. ✅ URLs organizadas y RESTful
8. ✅ Modelos registrados en admin.py

### 9.2 Aprendizajes Clave

- Implementación de relaciones entre modelos
- Uso efectivo de ModelForms para validación
- Sistema de templates de Django con herencia
- Organización de URLs y vistas
- Buenas prácticas de desarrollo web

### 9.3 Posibles Mejoras Futuras

- Implementar autenticación de usuarios
- Agregar reportes en PDF
- Sistema de notificaciones por email
- Dashboard con gráficos estadísticos
- API REST con Django REST Framework
- Tests automatizados
- Deploy en servidor de producción

---

## 10. Referencias

- Documentación oficial de Django: https://docs.djangoproject.com/
- Bootstrap 5: https://getbootstrap.com/
- Python Official Documentation: https://docs.python.org/

---

## 11. Información del Proyecto

**Nombre del Proyecto:** Sistema de Gestión Académica  
**Tecnología:** Python + Django  
**Versión Django:** 5.2.8  
**Fecha:** Noviembre 2025  
**Tipo:** Proyecto Académico - Programación Web

---

**Autor:** Angélica Cárdenas  
**Repositorio:** [Pendiente de subir a GitHub]
