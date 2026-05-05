def notificaciones_no_leidas(request):
    if request.user.is_authenticated:
        # Mensajes directos no leídos en conversaciones aceptadas
        conversaciones = request.user.conversaciones.filter(estado="aceptada")
        mensajes_no_leidos = 0
        for c in conversaciones:
            mensajes_no_leidos += c.mensajes.filter(leido=False).exclude(remitente=request.user).count()

        # Solicitudes pendientes (conversaciones donde el último mensaje NO fue enviado por mí)
        solicitudes = 0
        for c in request.user.conversaciones.filter(estado="pendiente"):
            ultimo = c.mensajes.last()
            if ultimo and ultimo.remitente != request.user:
                solicitudes += 1

        return {
            "notificaciones_count": request.user.notificaciones.filter(leida=False).count(),
            "mensajes_no_leidos_count": mensajes_no_leidos,
            "solicitudes_count": solicitudes,
        }
    return {"notificaciones_count": 0, "mensajes_no_leidos_count": 0, "solicitudes_count": 0}
