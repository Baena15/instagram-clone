from django.urls import path
from . import views

app_name = "messages_app"

urlpatterns = [
    path("inbox/", views.inbox_view, name="inbox"),
    path("t/<str:username>/", views.chat_view, name="chat"),
    path("aceptar/<int:conversacion_id>/", views.aceptar_conversacion, name="aceptar"),
    path("rechazar/<int:conversacion_id>/", views.rechazar_conversacion, name="rechazar"),
]
