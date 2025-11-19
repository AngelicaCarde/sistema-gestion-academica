from django.contrib import admin
from .models import Profesor, Curso, Estudiante, Inscripcion


@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'email', 'especialidad', 'fecha_contratacion', 'activo']
    list_filter = ['activo', 'especialidad', 'fecha_contratacion']
    search_fields = ['nombre', 'email', 'especialidad']
    list_per_page = 20


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ['codigo', 'nombre', 'nivel', 'creditos', 'profesor', 'cupo_maximo', 'activo']
    list_filter = ['nivel', 'activo', 'profesor']
    search_fields = ['codigo', 'nombre', 'descripcion']
    list_per_page = 20


@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ['matricula', 'nombre', 'email', 'fecha_ingreso', 'activo']
    list_filter = ['activo', 'fecha_ingreso']
    search_fields = ['matricula', 'nombre', 'email']
    list_per_page = 20


@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display = ['estudiante', 'curso', 'fecha_inscripcion', 'calificacion', 'estado']
    list_filter = ['estado', 'fecha_inscripcion', 'curso']
    search_fields = ['estudiante__nombre', 'estudiante__matricula', 'curso__nombre']
    list_per_page = 20
