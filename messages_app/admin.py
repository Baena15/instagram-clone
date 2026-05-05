from django.contrib import admin
from .models import Conversacion, MensajeDirecto


class MensajeInline(admin.TabularInline):
    model = MensajeDirecto
    extra = 0


@admin.register(Conversacion)
class ConversacionAdmin(admin.ModelAdmin):
    list_display = ["id", "creado", "actualizado"]
    filter_horizontal = ["participantes"]
    inlines = [MensajeInline]


@admin.register(MensajeDirecto)
class MensajeDirectoAdmin(admin.ModelAdmin):
    list_display = ["remitente", "conversacion", "texto", "leido", "creado"]
    list_filter = ["leido", "creado"]
