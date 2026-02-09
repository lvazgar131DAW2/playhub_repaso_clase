from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.


class Categoria(models.Model):
    nombre = models.CharField(
        max_length=50,
        verbose_name="Nombre",
    )

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ['nombre']

    def __str__(self):
        return f"Categoria {self.nombre}"



PLATAFORMA = [
    ('PC','PC'),
    ('PS5','Play Station 5'),
    ('XBOX','Xbox'),
    ('SWITCH','Nintendo Switch'),
]


class Juego(models.Model):
    titulo = models.CharField(
        max_length=200,
        verbose_name="Titulo")

    plataforma = models.CharField(
        choices=PLATAFORMA,
        max_length=20,
        verbose_name="Plataforma",
    )

    precio = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name="Precio",
    )

    fecha_lanzamiento = models.DateField(
        verbose_name="Fecha de la lanzamiento",
    )

    categorias = models.ManyToManyField(
        Categoria,
        verbose_name="Categorias",
        related_name="juegos",
        blank=True,
    )


    def clen(self):
        if self.precio is not None and self.precio <= 0:
            raise ValidationError("Precio no valido")

    def __str__(self):
        return f"Juego {self.titulo} - Categoria {self.categorias}"