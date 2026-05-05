from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.utils.decorators import method_decorator
from django.views.generic import ListView, DetailView, UpdateView

from users.models import Perfil, Seguimiento, Notificacion
from users.forms.perfil_forms import PerfilForm, UserUpdateForm


class PerfilListView(ListView):
    model = Perfil
    template_name = "users/perfil_list.html"
    context_object_name = "perfiles"


class PerfilDetailView(DetailView):
    model = Perfil
    template_name = "users/perfil_detail.html"
    context_object_name = "perfil"
    slug_field = "usuario__username"
    slug_url_kwarg = "username"

    def get_object(self, queryset=None):
        username = self.kwargs.get("username")
        user = get_object_or_404(User, username=username)
        perfil, created = Perfil.objects.get_or_create(usuario=user)
        return perfil

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        usuario = self.object.usuario
        context["publicaciones"] = usuario.publicaciones.all()
        context["seguidores_count"] = usuario.seguidores.count()
        context["siguiendo_count"] = usuario.siguiendo.count()
        if self.request.user.is_authenticated:
            context["yo_siguiendo"] = Seguimiento.objects.filter(
                seguidor=self.request.user, seguido=usuario
            ).exists()
        return context


@method_decorator(login_required, name="dispatch")
class PerfilUpdateView(UpdateView):
    model = Perfil
    form_class = PerfilForm
    template_name = "users/editar_perfil.html"

    def get_object(self, queryset=None):
        perfil, created = Perfil.objects.get_or_create(usuario=self.request.user)
        return perfil

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if "user_form" not in context:
            context["user_form"] = UserUpdateForm(instance=self.request.user)
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        perfil_form = PerfilForm(request.POST, request.FILES, instance=self.object)
        user_form = UserUpdateForm(request.POST, instance=request.user)

        if perfil_form.is_valid() and user_form.is_valid():
            user_form.save()
            perfil_form.save()
            messages.success(request, "Perfil actualizado correctamente")
            return redirect(self.get_success_url())
        else:
            return self.render_to_response(
                self.get_context_data(form=perfil_form, user_form=user_form)
            )

    def get_success_url(self):
        return reverse("profile:detail", kwargs={"username": self.request.user.username})


@login_required
def seguir_usuario(request, user_id):
    usuario_a_seguir = get_object_or_404(User, pk=user_id)
    if request.user != usuario_a_seguir:
        seguimiento, creado = Seguimiento.objects.get_or_create(
            seguidor=request.user, seguido=usuario_a_seguir
        )
        if not creado:
            seguimiento.delete()
        else:
            from users.models import Notificacion
            Notificacion.objects.create(
                usuario=usuario_a_seguir,
                emisor=request.user,
                tipo="follow",
                texto=f"{request.user.username} comenzó a seguirte",
            )
    return redirect("profile:detail", username=usuario_a_seguir.username)


@login_required
def buscar_view(request):
    query = request.GET.get("q", "").strip()
    resultados = []
    if query:
        resultados = Perfil.objects.filter(
            Q(usuario__username__icontains=query) |
            Q(usuario__first_name__icontains=query) |
            Q(usuario__last_name__icontains=query)
        ).select_related("usuario")[:20]
    return render(request, "users/buscar.html", {"query": query, "resultados": resultados})


@login_required
def eliminar_cuenta(request):
    if request.method == "POST":
        username = request.user.username
        request.user.delete()
        messages.info(request, f"La cuenta @{username} ha sido eliminada")
        return redirect("core:home")
    return render(request, "users/eliminar_cuenta.html")


@login_required
def notificaciones_view(request):
    notificaciones = Notificacion.objects.filter(usuario=request.user).select_related("emisor", "publicacion")
    notificaciones.filter(leida=False).update(leida=True)
    return render(request, "users/notificaciones.html", {"notificaciones": notificaciones})
