from django.urls import path
from .views import HomeView, contacto_view

app_name = "core"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("contacto/", contacto_view, name="contacto"),
]
