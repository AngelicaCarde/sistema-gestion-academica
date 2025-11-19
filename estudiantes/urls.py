from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # URLs Profesores
    path('profesores/', views.profesor_lista, name='profesor_lista'),
    path('profesores/crear/', views.profesor_crear, name='profesor_crear'),
    path('profesores/<int:pk>/editar/', views.profesor_editar, name='profesor_editar'),
    path('profesores/<int:pk>/eliminar/', views.profesor_eliminar, name='profesor_eliminar'),
    
    # URLs Cursos
    path('cursos/', views.curso_lista, name='curso_lista'),
    path('cursos/crear/', views.curso_crear, name='curso_crear'),
    path('cursos/<int:pk>/editar/', views.curso_editar, name='curso_editar'),
    path('cursos/<int:pk>/eliminar/', views.curso_eliminar, name='curso_eliminar'),
    
    # URLs Estudiantes
    path('estudiantes/', views.estudiante_lista, name='estudiante_lista'),
    path('estudiantes/crear/', views.estudiante_crear, name='estudiante_crear'),
    path('estudiantes/<int:pk>/editar/', views.estudiante_editar, name='estudiante_editar'),
    path('estudiantes/<int:pk>/eliminar/', views.estudiante_eliminar, name='estudiante_eliminar'),
    
    # URLs Inscripciones
    path('inscripciones/', views.inscripcion_lista, name='inscripcion_lista'),
    path('inscripciones/crear/', views.inscripcion_crear, name='inscripcion_crear'),
    path('inscripciones/<int:pk>/editar/', views.inscripcion_editar, name='inscripcion_editar'),
    path('inscripciones/<int:pk>/eliminar/', views.inscripcion_eliminar, name='inscripcion_eliminar'),
]
