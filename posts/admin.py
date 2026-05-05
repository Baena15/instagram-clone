from django.contrib import admin
from .models import Publicacion, MeGusta, Comentario


class ComentarioInline(admin.TabularInline):
    model = Comentario
    extra = 0


class MeGustaInline(admin.TabularInline):
    model = MeGusta
    extra = 0


@admin.register(Publicacion)
class PublicacionAdmin(admin.ModelAdmin):
    list_display = ["autor", "descripcion", "creado", "actualizado"]
    list_filter = ["creado", "autor"]
    search_fields = ["descripcion", "autor__username"]
    inlines = [ComentarioInline, MeGustaInline]


@admin.register(MeGusta)
class MeGustaAdmin(admin.ModelAdmin):
    list_display = ["usuario", "publicacion", "fecha"]
    list_filter = ["fecha"]
    search_fields = ["usuario__username"]


@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ["usuario", "publicacion", "texto", "creado"]
    list_filter = ["creado"]
    search_fields = ["texto", "usuario__username"]
