from django.db import models
from django.contrib.auth.models import User


class Comentario(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comentarios")
    publicacion = models.ForeignKey("Publicacion", on_delete=models.CASCADE, related_name="comentarios")
    texto = models.TextField()
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"
        ordering = ["-creado"]

    def __str__(self):
        return f"Comentario de {self.usuario.username} en {self.publicacion.id}"
