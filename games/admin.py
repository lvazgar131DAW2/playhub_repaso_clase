from django.contrib import admin
from .models import Juego,Categoria

# Register your models here.
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)
    ordering = ('nombre',)


@admin.register(Juego)
class JuegoAdmin(admin.ModelAdmin):
    list_display = ('titulo','plataforma','precio','fecha_lanzamiento','get_categorias')
    search_fields = ('titulo',)
    list_filter = ('plataforma','fecha_lanzamiento','categorias')
    ordering = ('-fecha_lanzamiento',)
    filter_horizontal = ('categorias',)

    fieldsets = (
        ('Información del juego', {
            'fields': ('titulo','plataforma')
        }),
        ('Detalles', {
            'fields': ('fecha_lanzamiento','precio')
        }),
        ('Categorías', {
            'fields': ('categorias',)
    })
    )


    def get_categorias(self, obj):
        return " ,".join([c.nombre for c in obj.categorias.all()])
    get_categorias.short_description = "Categoria"