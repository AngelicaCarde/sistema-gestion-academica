# Instrucciones para Subir el Proyecto a GitHub

## Pasos para crear el repositorio en GitHub y subir el proyecto:

### 1. Crear Repositorio en GitHub
1. Ve a https://github.com
2. Inicia sesión en tu cuenta
3. Click en el botón "+" en la esquina superior derecha
4. Selecciona "New repository"
5. Configura el repositorio:
   - **Repository name:** `sistema-gestion-academica`
   - **Description:** Sistema de Gestión Académica con Django - Proyecto Académico
   - **Visibility:** Public o Private (según prefieras)
   - **NO** marques "Initialize this repository with a README" (ya tenemos uno)
6. Click en "Create repository"

### 2. Conectar tu Repositorio Local con GitHub

Después de crear el repositorio, GitHub te mostrará instrucciones. Usa estos comandos en tu terminal:

```bash
# Asegúrate de estar en el directorio del proyecto
cd /Users/angelicacardenas/proyecto_final

# Agregar el repositorio remoto (reemplaza TU_USUARIO con tu usuario de GitHub)
git remote add origin https://github.com/TU_USUARIO/sistema-gestion-academica.git

# Verificar que el remoto se agregó correctamente
git remote -v

# Subir el código a GitHub
git branch -M main
git push -u origin main
```

### 3. Verificación

Después de ejecutar estos comandos:
1. Actualiza la página de tu repositorio en GitHub
2. Deberías ver todos los archivos del proyecto
3. Verifica que aparezca el README.md en la página principal

### 4. Actualizar el README con la URL del Repositorio

Una vez que tengas la URL de tu repositorio, actualiza estos archivos:

**README.md:**
```markdown
## 🔗 Repositorio
https://github.com/TU_USUARIO/sistema-gestion-academica
```

**DOCUMENTACION.md (sección 11):**
```markdown
**Repositorio:** https://github.com/TU_USUARIO/sistema-gestion-academica
```

Luego actualiza GitHub:
```bash
git add README.md DOCUMENTACION.md
git commit -m "Actualizar URL del repositorio"
git push
```

### 5. Comandos Útiles de Git

```bash
# Ver estado de los archivos
git status

# Ver historial de commits
git log --oneline

# Hacer cambios y subirlos
git add .
git commit -m "Descripción de los cambios"
git push

# Descargar cambios (si trabajas desde otro equipo)
git pull
```

### 6. Configuración de Git (si no lo has hecho antes)

```bash
# Configurar nombre de usuario
git config --global user.name "Tu Nombre"

# Configurar email
git config --global user.email "tu.email@ejemplo.com"

# Verificar configuración
git config --list
```

### 7. Archivo requirements.txt (Opcional pero Recomendado)

Para facilitar la instalación de dependencias, crea un archivo requirements.txt:

```bash
cd /Users/angelicacardenas/proyecto_final
source venv/bin/activate
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Agregar requirements.txt"
git push
```

Esto permite a otros instalar todas las dependencias con:
```bash
pip install -r requirements.txt
```

---

## ✅ Checklist Final

Antes de entregar el proyecto, verifica:

- [ ] Repositorio creado en GitHub
- [ ] Código subido correctamente
- [ ] README.md visible en GitHub
- [ ] DOCUMENTACION.md incluida
- [ ] .gitignore funcionando (venv/ no debe aparecer en GitHub)
- [ ] URL del repositorio actualizada en la documentación
- [ ] Proyecto funciona localmente (`python manage.py runserver`)

---

## 📦 Contenido del Repositorio

Tu repositorio debe contener:
```
sistema-gestion-academica/
├── estudiantes/                 # Aplicación Django
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── gestion_academica/           # Configuración del proyecto
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── .gitignore                   # Archivos ignorados
├── DOCUMENTACION.md             # Documentación completa
├── README.md                    # Introducción
├── manage.py                    # Script de Django
└── requirements.txt             # Dependencias (opcional)
```

---

## 🎥 Para el Video

Al grabar el video, muestra:
1. Estructura del proyecto en el explorador de archivos
2. Código de los modelos (models.py)
3. Panel de administración funcionando
4. Operaciones CRUD:
   - Crear un profesor
   - Crear un curso
   - Crear un estudiante
   - Crear una inscripción
5. Navegación entre las diferentes secciones
6. Repositorio de GitHub con el código

---

## 📄 Para el PDF

Convierte DOCUMENTACION.md a PDF:

**Opción 1 - Usando VS Code:**
1. Instala la extensión "Markdown PDF"
2. Abre DOCUMENTACION.md
3. Click derecho → "Markdown PDF: Export (pdf)"

**Opción 2 - Online:**
1. Ve a https://www.markdowntopdf.com/
2. Sube el archivo DOCUMENTACION.md
3. Descarga el PDF generado

**Opción 3 - Usando pandoc:**
```bash
pandoc DOCUMENTACION.md -o DOCUMENTACION.pdf
```

---

## 💡 Notas Importantes

- NO subas el archivo `db.sqlite3` a GitHub (ya está en .gitignore)
- NO subas la carpeta `venv/` (ya está en .gitignore)
- NO subas archivos con contraseñas o datos sensibles
- El archivo SECRET_KEY en settings.py es solo para desarrollo

---

¡Proyecto listo para entregar! 🎉
