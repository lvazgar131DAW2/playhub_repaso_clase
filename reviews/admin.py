from django.contrib import admin
from .models import Review,PerfilUsuario

# Register your models here.
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('get_juego','get_usuario','puntuacion','fecha')
    search_fields = ('juego__titulo','usuario__username','comentario')
    list_filter = ('puntuacion','fecha','juego__plataforma')
    ordering = ('-fecha',)
    readonly_fields = ('fecha',)
    fieldsets = (
    ('Relaciones', {
        'fields': ('juego','usuario')
    }),
    ("Valoración", {
        'fields': ('puntuacion','comentario')
    }),
    ("Metadatos", {
        'fields': ('fecha',)
    })
    )


    def get_juego(self, obj):
        return obj.juego.titulo
    get_juego.short_description = "Juego"
    get_juego.admin_order_field = "juego__titulo"

    def get_usuario(self, obj):
        return obj.usuario.username
    get_usuario.short_description = "Usuario"
    get_usuario.admin_order_field = "usuario__username"


@admin.register(PerfilUsuario)
class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ('get_username','plataforma_favorita')
    search_fields = ('user__username','bio')
    list_filter = ('plataforma_favorita',)

    def get_username(self, obj):
        return obj.user.username
    get_username.short_description = "Usuario"
    get_username.admin_order_field = "user__username"