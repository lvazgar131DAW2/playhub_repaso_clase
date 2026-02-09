from django import forms
from django.forms import ModelForm
from .models import Review,PerfilUsuario
from django.core.exceptions import ValidationError

class ReviewForm(ModelForm):
    class Meta:
        model = Review
        fields = ['juego','puntuacion','comentario']
        widgets = {
            'juego': forms.TextInput(attrs={
                'class': 'form-control',
            }),


            'puntuacion': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'max': 10,
                'step': 1,
            }),


            'comentario': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Escribe tu reseña aquí',
            }),
        }

    def clean_comentario(self):
        comentario = self.cleaned_data['comentario']
        if comentario is not None and len(comentario) < 50:
            raise ValidationError("El comentario debe tener un mínimo de 50 caracteres.")
        return comentario

    def clean_puntuacion(self):
        puntuacion = self.cleaned_data['puntuacion']
        if puntuacion is not None:
            if puntuacion < 1 or puntuacion > 10:
                raise ValidationError("La puntuacion debe tener entre 1 y 10.")
        return puntuacion

class PerfilUsuarioForm(ModelForm):
    class Meta:
        model = PerfilUsuario
        fields = ['bio','plataforma_favorita','avatar_url']
        widgets = {
            'bio': forms.TextInput(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Cuentanos lo que quieras sobre ti y tus gustos en videojuegos.',
            }),

            'plataforma_favorita': forms.Select(attrs={
                'class': 'form-control',
            }),

            'avatar_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://ejemplo.com/avatar.jpg',
            })
        }

    def clean_bio(self):
        bio = self.cleaned_data['bio']
        if bio is not None and len(bio) < 25:
            raise ValidationError("La bio debe tener al menos 25 caracteres.")
        return bio