from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Profesor, Curso, Estudiante, Inscripcion
from .forms import ProfesorForm, CursoForm, EstudianteForm, InscripcionForm


# Vista principal
def home(request):
    """Vista principal del sistema"""
    total_profesores = Profesor.objects.filter(activo=True).count()
    total_cursos = Curso.objects.filter(activo=True).count()
    total_estudiantes = Estudiante.objects.filter(activo=True).count()
    total_inscripciones = Inscripcion.objects.filter(estado='activa').count()
    
    context = {
        'total_profesores': total_profesores,
        'total_cursos': total_cursos,
        'total_estudiantes': total_estudiantes,
        'total_inscripciones': total_inscripciones,
    }
    return render(request, 'estudiantes/home.html', context)


# ==================== CRUD PROFESORES ====================
def profesor_lista(request):
    """Lista todos los profesores"""
    profesores = Profesor.objects.all()
    return render(request, 'estudiantes/profesor_lista.html', {'profesores': profesores})


def profesor_crear(request):
    """Crea un nuevo profesor"""
    if request.method == 'POST':
        form = ProfesorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profesor creado exitosamente.')
            return redirect('profesor_lista')
    else:
        form = ProfesorForm()
    return render(request, 'estudiantes/profesor_form.html', {'form': form, 'accion': 'Crear'})


def profesor_editar(request, pk):
    """Edita un profesor existente"""
    profesor = get_object_or_404(Profesor, pk=pk)
    if request.method == 'POST':
        form = ProfesorForm(request.POST, instance=profesor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profesor actualizado exitosamente.')
            return redirect('profesor_lista')
    else:
        form = ProfesorForm(instance=profesor)
    return render(request, 'estudiantes/profesor_form.html', {'form': form, 'accion': 'Editar'})


def profesor_eliminar(request, pk):
    """Elimina un profesor"""
    profesor = get_object_or_404(Profesor, pk=pk)
    if request.method == 'POST':
        profesor.delete()
        messages.success(request, 'Profesor eliminado exitosamente.')
        return redirect('profesor_lista')
    return render(request, 'estudiantes/profesor_confirmar_eliminar.html', {'profesor': profesor})


# ==================== CRUD CURSOS ====================
def curso_lista(request):
    """Lista todos los cursos"""
    cursos = Curso.objects.all().select_related('profesor')
    return render(request, 'estudiantes/curso_lista.html', {'cursos': cursos})


def curso_crear(request):
    """Crea un nuevo curso"""
    if request.method == 'POST':
        form = CursoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Curso creado exitosamente.')
            return redirect('curso_lista')
    else:
        form = CursoForm()
    return render(request, 'estudiantes/curso_form.html', {'form': form, 'accion': 'Crear'})


def curso_editar(request, pk):
    """Edita un curso existente"""
    curso = get_object_or_404(Curso, pk=pk)
    if request.method == 'POST':
        form = CursoForm(request.POST, instance=curso)
        if form.is_valid():
            form.save()
            messages.success(request, 'Curso actualizado exitosamente.')
            return redirect('curso_lista')
    else:
        form = CursoForm(instance=curso)
    return render(request, 'estudiantes/curso_form.html', {'form': form, 'accion': 'Editar'})


def curso_eliminar(request, pk):
    """Elimina un curso"""
    curso = get_object_or_404(Curso, pk=pk)
    if request.method == 'POST':
        curso.delete()
        messages.success(request, 'Curso eliminado exitosamente.')
        return redirect('curso_lista')
    return render(request, 'estudiantes/curso_confirmar_eliminar.html', {'curso': curso})


# ==================== CRUD ESTUDIANTES ====================
def estudiante_lista(request):
    """Lista todos los estudiantes"""
    estudiantes = Estudiante.objects.all()
    return render(request, 'estudiantes/estudiante_lista.html', {'estudiantes': estudiantes})


def estudiante_crear(request):
    """Crea un nuevo estudiante"""
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Estudiante creado exitosamente.')
            return redirect('estudiante_lista')
    else:
        form = EstudianteForm()
    return render(request, 'estudiantes/estudiante_form.html', {'form': form, 'accion': 'Crear'})


def estudiante_editar(request, pk):
    """Edita un estudiante existente"""
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        form = EstudianteForm(request.POST, instance=estudiante)
        if form.is_valid():
            form.save()
            messages.success(request, 'Estudiante actualizado exitosamente.')
            return redirect('estudiante_lista')
    else:
        form = EstudianteForm(instance=estudiante)
    return render(request, 'estudiantes/estudiante_form.html', {'form': form, 'accion': 'Editar'})


def estudiante_eliminar(request, pk):
    """Elimina un estudiante"""
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        estudiante.delete()
        messages.success(request, 'Estudiante eliminado exitosamente.')
        return redirect('estudiante_lista')
    return render(request, 'estudiantes/estudiante_confirmar_eliminar.html', {'estudiante': estudiante})


# ==================== CRUD INSCRIPCIONES ====================
def inscripcion_lista(request):
    """Lista todas las inscripciones"""
    inscripciones = Inscripcion.objects.all().select_related('estudiante', 'curso')
    return render(request, 'estudiantes/inscripcion_lista.html', {'inscripciones': inscripciones})


def inscripcion_crear(request):
    """Crea una nueva inscripción"""
    if request.method == 'POST':
        form = InscripcionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Inscripción creada exitosamente.')
            return redirect('inscripcion_lista')
    else:
        form = InscripcionForm()
    return render(request, 'estudiantes/inscripcion_form.html', {'form': form, 'accion': 'Crear'})


def inscripcion_editar(request, pk):
    """Edita una inscripción existente"""
    inscripcion = get_object_or_404(Inscripcion, pk=pk)
    if request.method == 'POST':
        form = InscripcionForm(request.POST, instance=inscripcion)
        if form.is_valid():
            form.save()
            messages.success(request, 'Inscripción actualizada exitosamente.')
            return redirect('inscripcion_lista')
    else:
        form = InscripcionForm(instance=inscripcion)
    return render(request, 'estudiantes/inscripcion_form.html', {'form': form, 'accion': 'Editar'})


def inscripcion_eliminar(request, pk):
    """Elimina una inscripción"""
    inscripcion = get_object_or_404(Inscripcion, pk=pk)
    if request.method == 'POST':
        inscripcion.delete()
        messages.success(request, 'Inscripción eliminada exitosamente.')
        return redirect('inscripcion_lista')
    return render(request, 'estudiantes/inscripcion_confirmar_eliminar.html', {'inscripcion': inscripcion})
