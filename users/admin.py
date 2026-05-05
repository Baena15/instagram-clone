from django.contrib import admin
from .models import Perfil, Seguimiento, Notificacion


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ["usuario", "biografia", "sitio_web", "creado"]
    search_fields = ["usuario__username", "usuario__email"]
    list_filter = ["creado"]


@admin.register(Seguimiento)
class SeguimientoAdmin(admin.ModelAdmin):
    list_display = ["seguidor", "seguido", "fecha"]
    search_fields = ["seguidor__username", "seguido__username"]
    list_filter = ["fecha"]


@admin.register(Notificacion)
class NotificacionAdmin(admin.ModelAdmin):
    list_display = ["usuario", "tipo", "texto", "leida", "creado"]
    list_filter = ["tipo", "leida", "creado"]
