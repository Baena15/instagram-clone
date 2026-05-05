from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.contrib import messages
from .models import Conversacion, MensajeDirecto
from users.models import Seguimiento


def _se_siguen_mutuamente(u1, u2):
    """Devuelve True si u1 sigue a u2 y u2 sigue a u1."""
    return (
        Seguimiento.objects.filter(seguidor=u1, seguido=u2).exists()
        and Seguimiento.objects.filter(seguidor=u2, seguido=u1).exists()
    )


def _anotar_conversaciones(conversaciones, usuario):
    for c in conversaciones:
        c.otro = c.obtener_otro_participante(usuario)
        c.ultimo_mensaje = c.mensajes.last()
        c.no_leidos = c.mensajes.filter(leido=False).exclude(remitente=usuario).count()


@login_required
def inbox_view(request):
    todas = request.user.conversaciones.prefetch_related("participantes", "mensajes").all()

    aceptadas = [c for c in todas if c.estado == "aceptada"]
    solicitudes = [c for c in todas if c.estado == "pendiente" and c.es_solicitud_para(request.user)]
    enviadas = [c for c in todas if c.estado == "pendiente" and not c.es_solicitud_para(request.user)]
    bloqueadas = [c for c in todas if c.estado == "bloqueada"]

    _anotar_conversaciones(aceptadas, request.user)
    _anotar_conversaciones(solicitudes, request.user)
    _anotar_conversaciones(enviadas, request.user)

    return render(request, "messages_app/inbox.html", {
        "aceptadas": aceptadas,
        "solicitudes": solicitudes,
        "enviadas": enviadas,
        "bloqueadas_count": len(bloqueadas),
    })


@login_required
def chat_view(request, username):
    otro_usuario = get_object_or_404(User, username=username)
    if request.user == otro_usuario:
        return redirect("messages_app:inbox")

    conversacion = Conversacion.objects.filter(participantes=request.user).filter(participantes=otro_usuario).first()
    es_nueva = False
    if not conversacion:
        es_nueva = True
        # Si no se siguen mutuamente, la conversación empieza como pendiente
        estado_inicial = "aceptada" if _se_siguen_mutuamente(request.user, otro_usuario) else "pendiente"
        conversacion = Conversacion.objects.create(estado=estado_inicial)
        conversacion.participantes.add(request.user, otro_usuario)

    if request.method == "POST":
        # No permitir enviar si está bloqueada
        if conversacion.estado == "bloqueada":
            messages.warning(request, "No puedes enviar mensajes a esta conversación.")
            return redirect("messages_app:chat", username=username)

        texto = request.POST.get("texto", "").strip()
        if texto:
            MensajeDirecto.objects.create(
                conversacion=conversacion,
                remitente=request.user,
                texto=texto
            )
            # Al enviar un mensaje en una conversación aceptada, actualizar timestamp
            conversacion.save(update_fields=["actualizado"])
            # Notificar al otro participante
            otro = conversacion.obtener_otro_participante(request.user)
            if otro:
                from users.models import Notificacion
                Notificacion.objects.create(
                    usuario=otro,
                    emisor=request.user,
                    tipo="message",
                    texto=f"{request.user.username} te envió un mensaje",
                )
        return redirect("messages_app:chat", username=username)

    # Solo marcar como leídos si la conversación está aceptada
    if conversacion.estado == "aceptada":
        conversacion.mensajes.filter(leido=False).exclude(remitente=request.user).update(leido=True)

    mensajes = conversacion.mensajes.select_related("remitente").all()

    # Sidebar
    todas = request.user.conversaciones.prefetch_related("participantes", "mensajes").all()
    aceptadas_sidebar = [c for c in todas if c.estado == "aceptada"]
    _anotar_conversaciones(aceptadas_sidebar, request.user)

    return render(request, "messages_app/chat.html", {
        "conversacion": conversacion,
        "otro_usuario": otro_usuario,
        "mensajes": mensajes,
        "conversaciones": aceptadas_sidebar,
        "es_nueva": es_nueva,
    })


@login_required
def aceptar_conversacion(request, conversacion_id):
    conversacion = get_object_or_404(Conversacion, pk=conversacion_id, participantes=request.user)
    if conversacion.estado == "pendiente":
        conversacion.estado = "aceptada"
        conversacion.save(update_fields=["estado"])
        messages.success(request, "Solicitud aceptada. Ahora puedes chatear.")
    otro = conversacion.obtener_otro_participante(request.user)
    return redirect("messages_app:chat", username=otro.username)


@login_required
def rechazar_conversacion(request, conversacion_id):
    conversacion = get_object_or_404(Conversacion, pk=conversacion_id, participantes=request.user)
    if conversacion.estado == "pendiente":
        conversacion.estado = "bloqueada"
        conversacion.save(update_fields=["estado"])
        messages.info(request, "Solicitud rechazada.")
        return redirect("messages_app:inbox")
    otro = conversacion.obtener_otro_participante(request.user)
    return redirect("messages_app:chat", username=otro.username)
