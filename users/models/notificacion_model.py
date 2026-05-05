from django.db import models
from django.contrib.auth.models import User


class Notificacion(models.Model):
    TIPOS = [
        ("like", "Me gusta"),
        ("comment", "Comentario"),
        ("follow", "Seguimiento"),
        ("message", "Mensaje"),
    ]

    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notificaciones")
    emisor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notificaciones_enviadas", null=True, blank=True)
    tipo = models.CharField(max_length=20, choices=TIPOS)
    texto = models.CharField(max_length=255)
    publicacion = models.ForeignKey("posts.Publicacion", on_delete=models.CASCADE, null=True, blank=True)
    leida = models.BooleanField(default=False)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado"]

    def __str__(self):
        return f"{self.tipo}: {self.texto}"
