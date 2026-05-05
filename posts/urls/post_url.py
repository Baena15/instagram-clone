from django.urls import path
from posts.views import (
    PublicacionListView,
    PublicacionDetailView,
    PublicacionCreateView,
    PublicacionUpdateView,
    PublicacionDeleteView,
    dar_me_gusta,
    toggle_me_gusta,
    agregar_comentario,
    comentar_ajax,
    toggle_guardado,
)

app_name = "post"

urlpatterns = [
    path("", PublicacionListView.as_view(), name="list"),
    path("p/<pk>/", PublicacionDetailView.as_view(), name="detail"),
    path("create/", PublicacionCreateView.as_view(), name="create"),
    path("p/<pk>/edit/", PublicacionUpdateView.as_view(), name="update"),
    path("p/<pk>/delete/", PublicacionDeleteView.as_view(), name="delete"),
    path("p/<int:publicacion_id>/like/", dar_me_gusta, name="me_gusta"),
    path("p/<int:publicacion_id>/like/ajax/", toggle_me_gusta, name="me_gusta_ajax"),
    path("p/<int:publicacion_id>/comment/", agregar_comentario, name="comentar"),
    path("p/<int:publicacion_id>/comment/ajax/", comentar_ajax, name="comentar_ajax"),
    path("p/<int:publicacion_id>/save/ajax/", toggle_guardado, name="guardar_ajax"),
]
