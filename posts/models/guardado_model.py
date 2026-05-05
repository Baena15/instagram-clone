from django.db import models
from django.contrib.auth.models import User


class Guardado(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="guardados")
    publicacion = models.ForeignKey("Publicacion", on_delete=models.CASCADE, related_name="guardados")
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Guardado"
        verbose_name_plural = "Guardados"
        constraints = [
            models.UniqueConstraint(fields=["usuario", "publicacion"], name="unique_guardado")
        ]

    def __str__(self):
        return f"{self.usuario.username} guardó {self.publicacion.id}"
