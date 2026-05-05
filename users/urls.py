from django.urls import path
from django.contrib.auth import views as auth_views
from users.views import RegistroView, PerfilUpdateView, eliminar_cuenta

app_name = "users"

urlpatterns = [
    path("login/", auth_views.LoginView.as_view(template_name="users/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("register/", RegistroView.as_view(), name="registro"),
    path("edit/", PerfilUpdateView.as_view(), name="editar_perfil"),
    path(
        "password/",
        auth_views.PasswordChangeView.as_view(
            template_name="users/cambiar_password.html",
            success_url="/accounts/password/done/"
        ),
        name="cambiar_password"
    ),
    path("password/done/", auth_views.PasswordChangeDoneView.as_view(
        template_name="users/password_done.html"
    ), name="password_done"),
    path("delete/", eliminar_cuenta, name="eliminar_cuenta"),
]
