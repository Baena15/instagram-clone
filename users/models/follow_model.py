from django.db import models
from django.contrib.auth.models import User


class Seguimiento(models.Model):
    seguidor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="siguiendo")
    seguido = models.ForeignKey(User, on_delete=models.CASCADE, related_name="seguidores")
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Seguimiento"
        verbose_name_plural = "Seguimientos"
        constraints = [
            models.UniqueConstraint(fields=["seguidor", "seguido"], name="unique_seguimiento")
        ]

    def __str__(self):
        return f"{self.seguidor.username} sigue a {self.seguido.username}"
