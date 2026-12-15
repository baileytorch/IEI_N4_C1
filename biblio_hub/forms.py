from django import forms
from . import models as mo
from django.contrib.auth.models import Group, Permission


class FormularioGrupo(forms.ModelForm):
    permissions = forms.ModelMultipleChoiceField(
        queryset=Permission.objects.select_related("content_type").order_by(
            "content_type__app_label", "codename"
        ),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    usuarios = forms.ModelMultipleChoiceField(
        queryset=mo.Usuario.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = Group
        fields = ["name", "permissions"]
        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre Grupo...',
                    'type': 'text'
                }
            )}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['permissions'].queryset = Permission.objects.exclude(
            content_type__app_label__in=[
                'admin', 'auth', 'contenttypes', 'sessions']
        )
        if self.instance.pk:
            self.fields["usuarios"].initial = self.instance.user_set.all()

    def save(self, commit=True):
        group = super().save(commit=commit)
        if commit:
            group.user_set.set(self.cleaned_data["usuarios"])
        return group


class FormularioPais(forms.ModelForm):
    class Meta:
        model = mo.Pais
        fields = ['nombre', 'nacionalidad', 'iso_2', 'iso_3']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre País...',
                    'type': 'text'
                }
            ),
            'nacionalidad': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nacionalidad...',
                    'type': 'text'
                }
            ),
            'iso_2': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'ISO 2...',
                    'type': 'email'
                }
            ),
            'iso_3': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'ISO 3...',
                    'type': 'text'
                }
            )
        }


class FormularioRegion(forms.ModelForm):
    class Meta:
        model = mo.Region
        fields = ['codigo', 'region']
        widgets = {
            'codigo': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre Región...',
                    'type': 'text'
                }
            ),
            'region': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Código Región...',
                    'type': 'text'
                }
            )
        }


class FormularioProvincia(forms.ModelForm):
    class Meta:
        model = mo.Provincia
        fields = ['codigo', 'provincia', 'region']
        widgets = {
            'codigo': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Código Provincia...',
                    'type': 'text'
                }
            ),
            'provincia': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre Provincia...',
                    'type': 'text'
                }
            ),
            'region': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['region'].empty_label = '-- Selecciona una opción --'


class FormularioComuna(forms.ModelForm):
    class Meta:
        model = mo.Comuna
        fields = ['codigo', 'comuna', 'provincia']
        widgets = {
            'codigo': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Código Comuna...',
                    'type': 'text'
                }
            ),
            'comuna': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre Comuna...',
                    'type': 'text'
                }
            ),
            'provincia': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['provincia'].empty_label = '-- Selecciona una opción --'


class FormularioDireccion(forms.ModelForm):
    class Meta:
        model = mo.Direccion
        fields = [
            'comuna',
            'calle',
            'numero',
            'departamento'
        ]
        widgets = {
            'comuna': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'calle': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Calle...',
                    'type': 'text'
                }
            ),
            'numero': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Número...',
                    'type': 'text'
                }
            ),
            'departamento': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Departamento/Oficina...',
                    'type': 'text'
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['comuna'].empty_label = '-- Selecciona una opción --'


class FormularioBiblioteca(forms.ModelForm):
    class Meta:
        model = mo.Biblioteca
        fields = ['nombre', 'web', 'correo', 'telefono']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre Biblioteca...',
                    'type': 'text'
                }
            ),
            'web': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Página Web Biblioteca...',
                    'type': 'text'
                }
            ),
            'correo': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Correo contacto...',
                    'type': 'email'
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Teléfono contacto...',
                    'type': 'text'
                }
            )
        }


class FormularioAutor(forms.ModelForm):
    class Meta:
        model = mo.Autor
        fields = [
            'nombre',
            'pseudonimo',
            'nacionalidad',
            'fecha_nacimiento',
            'fecha_defuncion',
            'biografia'
        ]
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre Autor...',
                    'type': 'text'
                }
            ),
            'pseudonimo': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Pseudónimo Autor...',
                    'type': 'text'
                }
            ),
            'nacionalidad': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'fecha_nacimiento': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                    'placeholder': 'DD/MM/YYYY'
                }
            ),
            'fecha_defuncion': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                    'placeholder': 'DD/MM/YYYY'
                }
            ),
            'biografia': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['nacionalidad'].empty_label = '-- Selecciona una opción --'


class GeneroForm(forms.ModelForm):
    class Meta:
        model = mo.Genero
        fields = [
            'genero',
            'descripcion'
        ]
        widgets = {
            'genero': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Género Literario...',
                    'type': 'text'
                }),
            'descripcion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Descripción...',
                    'type': 'text'
                })
        }


class SubGeneroForm(forms.ModelForm):
    class Meta:
        model = mo.SubGenero
        fields = [
            'subgenero',
            'descripcion',
            'genero'
        ]
        widgets = {
            'subgenero': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Género Literario...',
                    'type': 'text'
                }),
            'descripcion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Descripción...',
                    'type': 'text'
                }),
            'genero': forms.Select(
                attrs={
                    'class': 'form-select'
                })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['genero'].empty_label = '-- Selecciona una opción --'

class FormularioEditorial(forms.ModelForm):
    class Meta:
        model = mo.Editorial
        fields = ['nombre', 'web', 'correo', 'telefono']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre Editorial...',
                    'type': 'text'
                }
            ),
            'web': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Página Web Editorial...',
                    'type': 'text'
                }
            ),
            'correo': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Correo contacto...',
                    'type': 'email'
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Teléfono contacto...',
                    'type': 'text'
                }
            )
        }


class FormularioEdicion(forms.ModelForm):
    class Meta:
        model = mo.Edicion
        fields = ['fecha_edicion', 'editorial', 'idioma']
        widgets = {
            'fecha_edicion': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                    'placeholder': 'DD/MM/YYYY'
                }
            ),
            'editorial': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'idioma': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['editorial'].empty_label = '-- Selecciona una opción --'
        self.fields['idioma'].empty_label = '-- Selecciona una opción --'


class FormularioLibro(forms.ModelForm):
    class Meta:
        model = mo.Libro
        fields = [
            'titulo',
            'paginas',
            'autor',
            'subgenero',
            'sinopsis'
        ]
        widgets = {
            'titulo': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Título Libro...',
                    'type': 'text'
                }
            ),
            'paginas': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'type': 'number'
                }
            ),
            'autor': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'subgenero': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'sinopsis': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['autor'].empty_label = '-- Selecciona una opción --'
        self.fields['subgenero'].empty_label = '-- Selecciona una opción --'


class FormularioEstado(forms.ModelForm):
    class Meta:
        model = mo.Estado
        fields = ['estado', 'descripcion']
        widgets = {
            'estado': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Estado...',
                    'type': 'text'
                }
            ),
            'descripcion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Descripción...',
                    'type': 'text'
                }
            )
        }


class FormularioUbicacion(forms.ModelForm):
    class Meta:
        model = mo.Ubicacion
        fields = ['codigo', 'ubicacion', 'descripcion']
        widgets = {
            'codigo': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Código Ubicación...',
                    'type': 'text'
                }
            ),
            'ubicacion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ubicación Física...',
                    'type': 'text'
                }
            ),
            'descripcion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Descripción...',
                    'type': 'text'
                }
            )
        }


class FormularioInventario(forms.ModelForm):
    class Meta:
        model = mo.Inventario
        fields = [
            'libro',
            'estado',
            'ubicacion',
            'gtin'
        ]
        widgets = {
            'libro': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'estado': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'ubicacion': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'gtin': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Código Barras (GTIN)...',
                    'type': 'text'
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['libro'].empty_label = '-- Selecciona una opción --'
        self.fields['estado'].empty_label = '-- Selecciona una opción --'
        self.fields['ubicacion'].empty_label = '-- Selecciona una opción --'
