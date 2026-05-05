from django.db import models
from django.contrib.auth.models import User


class Publicacion(models.Model):
    autor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="publicaciones")
    imagen = models.ImageField(upload_to="publicaciones/")
    descripcion = models.TextField(blank=True, null=True)
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Publicación"
        verbose_name_plural = "Publicaciones"
        ordering = ["-creado"]

    def __str__(self):
        return f"Publicación de {self.autor.username} ({self.creado.date()})"
