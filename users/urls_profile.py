from django.urls import path
from users.views import PerfilListView, PerfilDetailView, seguir_usuario, buscar_view, notificaciones_view

app_name = "profile"

urlpatterns = [
    path("explore/people/", PerfilListView.as_view(), name="list"),
    path("search/", buscar_view, name="buscar"),
    path("notifications/", notificaciones_view, name="notificaciones"),
    path("ajax/follow/<int:user_id>/", seguir_usuario, name="seguir"),
    path("<str:username>/", PerfilDetailView.as_view(), name="detail"),
]
