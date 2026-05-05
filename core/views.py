from django.views.generic import ListView
from django.shortcuts import render, redirect
from django.contrib import messages
from posts.models import Publicacion
from users.models import Perfil


class HomeView(ListView):
    model = Publicacion
    template_name = "core/home.html"
    context_object_name = "publicaciones"
    paginate_by = 10

    def get_queryset(self):
        qs = Publicacion.objects.select_related("autor__perfil").prefetch_related("me_gustas", "comentarios")
        if self.request.user.is_authenticated:
            seguidos_ids = list(self.request.user.siguiendo.values_list("seguido_id", flat=True))
            seguidos_ids.append(self.request.user.id)
            qs = qs.filter(autor_id__in=seguidos_ids)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            for pub in context["publicaciones"]:
                pub.dio_me_gusta = pub.me_gustas.filter(usuario=self.request.user).exists()
                pub.guardado = pub.guardados.filter(usuario=self.request.user).exists()
        context["perfiles"] = Perfil.objects.select_related("usuario").all()
        return context


def contacto_view(request):
    if not request.user.is_authenticated:
        return redirect("users:login")
    if request.method == "POST":
        nombre = request.POST.get("nombre", "")
        email = request.POST.get("email", "")
        mensaje_texto = request.POST.get("mensaje", "")
        # mensaje enviado (en producción usar logging o servicio de email)
        messages.success(request, "¡Gracias por contactarnos! Te responderemos pronto.")
    return render(request, "core/contacto.html")
