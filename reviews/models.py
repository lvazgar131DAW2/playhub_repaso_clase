from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import OneToOneField

from games.models import Juego
from django.contrib.auth.models import User

# Create your models here.
class Review(models.Model):

    juego = models.ForeignKey(
        Juego,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='Juego titulo')


    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='Usuario')

    puntuacion = models.IntegerField(
        verbose_name='Puntuacion',
    )

    comentario = models.TextField(
        verbose_name='Comentario',
    )

    fecha = models.DateField(
        verbose_name='Fecha',
        auto_now_add=True)


    class Meta:
        verbose_name = 'Review'
        verbose_name_plural = 'Reviews'
        ordering = ['-fecha']
        unique_together = ['juego', 'usuario']

    def clean(self):
        if self.puntuacion is not None:
            if self.puntuacion < 0 or self.puntuacion > 10:
                raise ValidationError("La puntuacion debe ser entre 0 y 10.")

        if self.comentario is not None and len(self.comentario) < 50:
            raise ValidationError("El comentario debe tener como mínimo 50 caracteres.")


    def __str__(self):
        return f"Reseña de: {self.usuario.username} al juego: {self.juego.titulo}."


PLATAFORMA_CHOICES = [
    ('PC','PC'),
    ('PS5','Play Station 5'),
    ('XBOX','Xbox'),
    ('SWITCH','Nintendo Switch'),
    ('Múltiples','Múltiples gustos'),
]


class PerfilUsuario(models.Model):
    user = OneToOneField(
        User,
        on_delete=models.CASCADE,
        verbose_name='Usuario',
        related_name='perfil_usuario')

    bio = models.TextField(
        verbose_name='Bio',
        help_text='Cuentanos algo sobre ti y tus gustos sobre los videojuegos.',
    )

    plataforma_favorita = models.CharField(
        verbose_name='Plataforma Favorita',
        max_length=20,
        choices=PLATAFORMA_CHOICES,
        default='PC',
    )

    avatar_url = models.URLField(
        verbose_name='Avatar url',
        blank=True,
    )

    class Meta:
        verbose_name = 'Perfil Usuario'
        verbose_name_plural = 'Perfil Usuarios'

    def __str__(self):
        return f"Perfil Usuario: {self.user.username}."

    def clean(self):
        if self.bio is not None and len(self.bio) < 25:
            raise ValidationError("La bio debe tener un mínimo de 25 caracteres.")