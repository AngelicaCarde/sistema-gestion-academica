from django import forms
from .models import Profesor, Curso, Estudiante, Inscripcion


class ProfesorForm(forms.ModelForm):
    """Formulario para Profesor"""
    class Meta:
        model = Profesor
        fields = ['nombre', 'email', 'telefono', 'especialidad', 'fecha_contratacion', 'activo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '555-1234'}),
            'especialidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Especialidad'}),
            'fecha_contratacion': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class CursoForm(forms.ModelForm):
    """Formulario para Curso"""
    class Meta:
        model = Curso
        fields = ['nombre', 'codigo', 'descripcion', 'creditos', 'nivel', 'profesor', 'cupo_maximo', 'activo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del curso'}),
            'codigo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: CS101'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Descripción del curso'}),
            'creditos': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 10}),
            'nivel': forms.Select(attrs={'class': 'form-control'}),
            'profesor': forms.Select(attrs={'class': 'form-control'}),
            'cupo_maximo': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class EstudianteForm(forms.ModelForm):
    """Formulario para Estudiante"""
    class Meta:
        model = Estudiante
        fields = ['nombre', 'matricula', 'email', 'telefono', 'fecha_nacimiento', 'fecha_ingreso', 'activo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'matricula': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Matrícula'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '555-1234'}),
            'fecha_nacimiento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'fecha_ingreso': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class InscripcionForm(forms.ModelForm):
    """Formulario para Inscripción"""
    class Meta:
        model = Inscripcion
        fields = ['estudiante', 'curso', 'calificacion', 'estado']
        widgets = {
            'estudiante': forms.Select(attrs={'class': 'form-control'}),
            'curso': forms.Select(attrs={'class': 'form-control'}),
            'calificacion': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 10, 'step': '0.01'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        estudiante = cleaned_data.get('estudiante')
        curso = cleaned_data.get('curso')
        
        # Validar que el curso tenga cupo disponible
        if curso and not curso.tiene_cupo():
            # Si es una edición, verificar si ya estaba inscrito
            if not self.instance.pk:
                raise forms.ValidationError(f'El curso {curso.codigo} no tiene cupo disponible.')
        
        return cleaned_data
