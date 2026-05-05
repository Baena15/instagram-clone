from django.db import models
from django.contrib.auth.models import User


class Conversacion(models.Model):
    ESTADOS = [
        ("aceptada", "Aceptada"),
        ("pendiente", "Pendiente"),
        ("bloqueada", "Bloqueada"),
    ]
    participantes = models.ManyToManyField(User, related_name="conversaciones")
    estado = models.CharField(max_length=20, choices=ESTADOS, default="aceptada")
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-actualizado"]

    def __str__(self):
        return f"Conversación {self.id}"

    def obtener_otro_participante(self, usuario):
        return self.participantes.exclude(pk=usuario.pk).first()

    def es_solicitud_para(self, usuario):
        """Devuelve True si esta conversación es una solicitud pendiente para el usuario dado."""
        if self.estado != "pendiente":
            return False
        otro = self.obtener_otro_participante(usuario)
        # Es solicitud para 'usuario' si el ÚLTIMO mensaje fue enviado por 'otro'
        ultimo = self.mensajes.last()
        return ultimo is not None and ultimo.remitente != usuario


class MensajeDirecto(models.Model):
    conversacion = models.ForeignKey(Conversacion, on_delete=models.CASCADE, related_name="mensajes")
    remitente = models.ForeignKey(User, on_delete=models.CASCADE, related_name="mensajes_enviados")
    texto = models.TextField()
    leido = models.BooleanField(default=False)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["creado"]

    def __str__(self):
        return f"De {self.remitente.username}: {self.texto[:30]}"
