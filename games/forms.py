from .models import Juego
from django.forms import ModelForm
from django import forms

class JuegoForm(ModelForm):
    class Meta:
        model = Juego
        fields = ['titulo', 'plataforma','precio','fecha_lanzamiento','categorias']
        widgets = {

            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Fortnite'
            }),


            'plataforma': forms.Select(attrs={
                'class': 'form-control'}),


            'precio': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0.01,
                'step': 0.01} ),


            'fecha_lanzamiento': forms.DateInput(attrs={
                'class': 'form-control',
                'type':'date'}),


            'categorias': forms.Select(attrs={
                'class': 'form-control'}),
        }