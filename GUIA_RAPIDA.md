# ⚡ Guía Rápida de Inicio

## Pasos para Ejecutar el Proyecto

### 1. Activar el Entorno Virtual
```bash
cd /Users/angelicacardenas/proyecto_final
source venv/bin/activate
```

### 2. Crear Superusuario (Primera vez)
```bash
python manage.py createsuperuser
```
Sigue las instrucciones:
- Username: `admin` (o el que prefieras)
- Email: tu email
- Password: (ingresa una contraseña)

### 3. Iniciar el Servidor
```bash
python manage.py runserver
```

### 4. Abrir en el Navegador

**Aplicación Principal:**
```
http://127.0.0.1:8000/
```

**Panel de Administración:**
```
http://127.0.0.1:8000/admin/
```
(Usa las credenciales del superusuario)

---

## 🎯 Orden Recomendado para Probar

1. **Crear Profesores** (al menos 2)
   - http://127.0.0.1:8000/profesores/crear/
   
2. **Crear Cursos** (al menos 2, asignar a profesores)
   - http://127.0.0.1:8000/cursos/crear/

3. **Crear Estudiantes** (al menos 2)
   - http://127.0.0.1:8000/estudiantes/crear/

4. **Crear Inscripciones** (inscribir estudiantes a cursos)
   - http://127.0.0.1:8000/inscripciones/crear/

5. **Probar CRUD**
   - Editar registros
   - Ver listas
   - Eliminar (con confirmación)

---

## 📊 URLs Principales

| Sección | URL |
|---------|-----|
| Inicio | http://127.0.0.1:8000/ |
| Profesores | http://127.0.0.1:8000/profesores/ |
| Cursos | http://127.0.0.1:8000/cursos/ |
| Estudiantes | http://127.0.0.1:8000/estudiantes/ |
| Inscripciones | http://127.0.0.1:8000/inscripciones/ |
| Admin | http://127.0.0.1:8000/admin/ |

---

## 🔍 Para Verificar el Código

### Ver Modelos
```bash
cat estudiantes/models.py
```

### Ver Formularios
```bash
cat estudiantes/forms.py
```

### Ver Vistas
```bash
cat estudiantes/views.py
```

### Ver Templates
```bash
ls -la estudiantes/templates/estudiantes/
```

---

## 🛑 Detener el Servidor

Presiona: `CTRL + C` en la terminal donde corre el servidor

---

## 📝 Datos de Prueba Sugeridos

### Profesor 1:
- Nombre: Juan Pérez García
- Email: juan.perez@academia.edu
- Teléfono: 555-1234
- Especialidad: Matemáticas
- Fecha Contratación: 2020-01-15
- Activo: ✓

### Profesor 2:
- Nombre: María López Sánchez
- Email: maria.lopez@academia.edu
- Teléfono: 555-5678
- Especialidad: Programación
- Fecha Contratación: 2021-03-10
- Activo: ✓

### Curso 1:
- Nombre: Introducción a Python
- Código: PY101
- Descripción: Curso básico de Python
- Créditos: 4
- Nivel: Básico
- Profesor: María López Sánchez
- Cupo Máximo: 30
- Activo: ✓

### Curso 2:
- Nombre: Álgebra Lineal
- Código: MAT201
- Descripción: Matemáticas avanzadas
- Créditos: 6
- Nivel: Intermedio
- Profesor: Juan Pérez García
- Cupo Máximo: 25
- Activo: ✓

### Estudiante 1:
- Nombre: Carlos Ramírez Torres
- Matrícula: 2024001
- Email: carlos.ramirez@estudiante.edu
- Teléfono: 555-9999
- Fecha Nacimiento: 2000-05-15
- Fecha Ingreso: 2024-08-01
- Activo: ✓

### Estudiante 2:
- Nombre: Ana Martínez Flores
- Matrícula: 2024002
- Email: ana.martinez@estudiante.edu
- Teléfono: 555-8888
- Fecha Nacimiento: 2001-11-20
- Fecha Ingreso: 2024-08-01
- Activo: ✓

### Inscripción 1:
- Estudiante: Carlos Ramírez Torres
- Curso: Introducción a Python
- Calificación: (dejar en blanco o poner 8.5)
- Estado: Activa

### Inscripción 2:
- Estudiante: Ana Martínez Flores
- Curso: Álgebra Lineal
- Calificación: 9.0
- Estado: Completada

---

## ✅ Checklist de Pruebas

- [ ] Servidor inicia sin errores
- [ ] Página de inicio muestra estadísticas
- [ ] Crear un profesor funciona
- [ ] Listar profesores muestra datos
- [ ] Editar profesor actualiza datos
- [ ] Eliminar profesor pide confirmación
- [ ] Crear curso con profesor asignado funciona
- [ ] Listar cursos muestra cupo/inscritos
- [ ] Crear estudiante con matrícula única
- [ ] Crear inscripción valida cupo
- [ ] No permite inscripción duplicada
- [ ] Panel admin accesible con superusuario
- [ ] Navegación entre secciones funciona
- [ ] Mensajes flash aparecen correctamente

---

## 🎥 Para el Video de Demostración

1. **Mostrar estructura** (15 seg)
   - Explorador de archivos
   - Carpetas principales

2. **Mostrar código** (30 seg)
   - models.py (4 modelos)
   - forms.py (4 formularios)
   - views.py (vistas CRUD)

3. **Demostrar funcionalidad** (2-3 min)
   - Iniciar servidor
   - Navegar a página principal
   - Crear un profesor
   - Crear un curso
   - Crear un estudiante
   - Inscribir estudiante a curso
   - Mostrar listas con datos
   - Panel de admin

4. **Mostrar características** (30 seg)
   - Validaciones funcionando
   - Mensajes de confirmación
   - Responsive design
   - Navegación fluida

5. **Mostrar documentación** (15 seg)
   - DOCUMENTACION.md
   - README.md
   - Repositorio Git

**Total: ~4 minutos**

---

## 🚀 ¡Listo para Demostrar!

El proyecto está completo y funcionando. Sigue esta guía para una demostración exitosa.

**Buena suerte! 🎉**
