from django.db import models
from django.contrib.auth.models import User


class MeGusta(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="me_gustas")
    publicacion = models.ForeignKey("Publicacion", on_delete=models.CASCADE, related_name="me_gustas")
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Me gusta"
        verbose_name_plural = "Me gusta"
        constraints = [
            models.UniqueConstraint(fields=["usuario", "publicacion"], name="unique_me_gusta")
        ]

    def __str__(self):
        return f"{self.usuario.username} le dio me gusta a {self.publicacion.id}"
