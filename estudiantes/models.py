from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Profesor(models.Model):
    """Modelo para gestionar profesores"""
    nombre = models.CharField(max_length=100, verbose_name="Nombre completo")
    email = models.EmailField(unique=True, verbose_name="Correo electrónico")
    telefono = models.CharField(max_length=15, verbose_name="Teléfono")
    especialidad = models.CharField(max_length=100, verbose_name="Especialidad")
    fecha_contratacion = models.DateField(verbose_name="Fecha de contratación")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    
    class Meta:
        verbose_name = "Profesor"
        verbose_name_plural = "Profesores"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} - {self.especialidad}"


class Curso(models.Model):
    """Modelo para gestionar cursos"""
    NIVELES = [
        ('basico', 'Básico'),
        ('intermedio', 'Intermedio'),
        ('avanzado', 'Avanzado'),
    ]
    
    nombre = models.CharField(max_length=150, verbose_name="Nombre del curso")
    codigo = models.CharField(max_length=10, unique=True, verbose_name="Código")
    descripcion = models.TextField(verbose_name="Descripción")
    creditos = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        verbose_name="Créditos"
    )
    nivel = models.CharField(max_length=15, choices=NIVELES, default='basico', verbose_name="Nivel")
    profesor = models.ForeignKey(
        Profesor, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='cursos',
        verbose_name="Profesor asignado"
    )
    cupo_maximo = models.IntegerField(
        validators=[MinValueValidator(1)],
        default=30,
        verbose_name="Cupo máximo"
    )
    activo = models.BooleanField(default=True, verbose_name="Activo")
    
    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"
        ordering = ['codigo']
    
    def __str__(self):
        return f"{self.codigo} - {self.nombre}"
    
    def obtener_inscritos(self):
        """Retorna el número de estudiantes inscritos"""
        return self.inscripciones.filter(estado='activa').count()
    
    def tiene_cupo(self):
        """Verifica si hay cupo disponible"""
        return self.obtener_inscritos() < self.cupo_maximo


class Estudiante(models.Model):
    """Modelo para gestionar estudiantes"""
    nombre = models.CharField(max_length=100, verbose_name="Nombre completo")
    matricula = models.CharField(max_length=10, unique=True, verbose_name="Matrícula")
    email = models.EmailField(unique=True, verbose_name="Correo electrónico")
    telefono = models.CharField(max_length=15, verbose_name="Teléfono")
    fecha_nacimiento = models.DateField(verbose_name="Fecha de nacimiento")
    fecha_ingreso = models.DateField(verbose_name="Fecha de ingreso")
    cursos = models.ManyToManyField(
        Curso, 
        through='Inscripcion',
        related_name='estudiantes',
        verbose_name="Cursos"
    )
    activo = models.BooleanField(default=True, verbose_name="Activo")
    
    class Meta:
        verbose_name = "Estudiante"
        verbose_name_plural = "Estudiantes"
        ordering = ['matricula']
    
    def __str__(self):
        return f"{self.matricula} - {self.nombre}"


class Inscripcion(models.Model):
    """Modelo para gestionar inscripciones de estudiantes a cursos"""
    ESTADOS = [
        ('activa', 'Activa'),
        ('completada', 'Completada'),
        ('cancelada', 'Cancelada'),
    ]
    
    estudiante = models.ForeignKey(
        Estudiante,
        on_delete=models.CASCADE,
        related_name='inscripciones',
        verbose_name="Estudiante"
    )
    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name='inscripciones',
        verbose_name="Curso"
    )
    fecha_inscripcion = models.DateField(auto_now_add=True, verbose_name="Fecha de inscripción")
    calificacion = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(10)],
        verbose_name="Calificación"
    )
    estado = models.CharField(
        max_length=15,
        choices=ESTADOS,
        default='activa',
        verbose_name="Estado"
    )
    
    class Meta:
        verbose_name = "Inscripción"
        verbose_name_plural = "Inscripciones"
        unique_together = ['estudiante', 'curso']
        ordering = ['-fecha_inscripcion']
    
    def __str__(self):
        return f"{self.estudiante.nombre} - {self.curso.nombre} ({self.estado})"
    
    def aprobo(self):
        """Verifica si el estudiante aprobó el curso"""
        if self.calificacion is not None:
            return self.calificacion >= 6.0
        return False
