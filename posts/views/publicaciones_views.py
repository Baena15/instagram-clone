from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.http import JsonResponse

from posts.models import Publicacion, MeGusta, Comentario


@method_decorator(login_required, name="dispatch")
class PublicacionListView(ListView):
    model = Publicacion
    template_name = "posts/publicacion_list.html"
    context_object_name = "publicaciones"
    paginate_by = 12


@method_decorator(login_required, name="dispatch")
class PublicacionDetailView(DetailView):
    model = Publicacion
    template_name = "posts/publicacion_detail.html"
    context_object_name = "publicacion"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context["dio_me_gusta"] = MeGusta.objects.filter(
                usuario=self.request.user, publicacion=self.object
            ).exists()
            context["guardado"] = Guardado.objects.filter(
                usuario=self.request.user, publicacion=self.object
            ).exists()
        return context


@method_decorator(login_required, name="dispatch")
class PublicacionCreateView(CreateView):
    model = Publicacion
    template_name = "posts/publicacion_form.html"
    fields = ["imagen", "descripcion"]
    success_url = reverse_lazy("posts:post:list")

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)


@method_decorator(login_required, name="dispatch")
class PublicacionUpdateView(UpdateView):
    model = Publicacion
    template_name = "posts/publicacion_form.html"
    fields = ["imagen", "descripcion"]

    def get_success_url(self):
        return reverse("posts:post:detail", kwargs={"pk": self.object.pk})

    def get_queryset(self):
        return Publicacion.objects.filter(autor=self.request.user)


@method_decorator(login_required, name="dispatch")
class PublicacionDeleteView(DeleteView):
    model = Publicacion
    template_name = "posts/publicacion_confirm_delete.html"
    success_url = reverse_lazy("posts:post:list")

    def get_queryset(self):
        return Publicacion.objects.filter(autor=self.request.user)


@login_required
def dar_me_gusta(request, publicacion_id):
    publicacion = get_object_or_404(Publicacion, pk=publicacion_id)
    me_gusta, creado = MeGusta.objects.get_or_create(
        usuario=request.user, publicacion=publicacion
    )
    if not creado:
        me_gusta.delete()
    return redirect("posts:post:detail", pk=publicacion_id)


@login_required
def toggle_me_gusta(request, publicacion_id):
    if request.headers.get("X-Requested-With") != "XMLHttpRequest":
        return JsonResponse({"error": "Forbidden"}, status=403)
    publicacion = get_object_or_404(Publicacion, pk=publicacion_id)
    me_gusta = MeGusta.objects.filter(usuario=request.user, publicacion=publicacion).first()
    liked = False
    if me_gusta:
        me_gusta.delete()
    else:
        MeGusta.objects.create(usuario=request.user, publicacion=publicacion)
        liked = True
        if publicacion.autor != request.user:
            from users.models import Notificacion
            Notificacion.objects.create(
                usuario=publicacion.autor,
                emisor=request.user,
                tipo="like",
                texto=f"A {request.user.username} le gustó tu publicación",
                publicacion=publicacion,
            )
    return JsonResponse({"liked": liked, "count": publicacion.me_gustas.count()})


@login_required
def agregar_comentario(request, publicacion_id):
    publicacion = get_object_or_404(Publicacion, pk=publicacion_id)
    if request.method == "POST":
        texto = request.POST.get("texto", "").strip()
        if texto:
            Comentario.objects.create(
                usuario=request.user, publicacion=publicacion, texto=texto
            )
    return redirect("posts:post:detail", pk=publicacion_id)


@login_required
def comentar_ajax(request, publicacion_id):
    if request.headers.get("X-Requested-With") != "XMLHttpRequest":
        return JsonResponse({"error": "Forbidden"}, status=403)
    publicacion = get_object_or_404(Publicacion, pk=publicacion_id)
    texto = request.POST.get("texto", "").strip()
    if not texto:
        return JsonResponse({"error": "Texto requerido"}, status=400)
    comentario = Comentario.objects.create(
        usuario=request.user, publicacion=publicacion, texto=texto
    )
    if publicacion.autor != request.user:
        from users.models import Notificacion
        Notificacion.objects.create(
            usuario=publicacion.autor,
            emisor=request.user,
            tipo="comment",
            texto=f"{request.user.username} comentó tu publicación",
            publicacion=publicacion,
        )
    return JsonResponse({
        "id": comentario.id,
        "texto": comentario.texto,
        "usuario": comentario.usuario.username,
        "creado": "Ahora",
    })


@login_required
def toggle_guardado(request, publicacion_id):
    if request.headers.get("X-Requested-With") != "XMLHttpRequest":
        return JsonResponse({"error": "Forbidden"}, status=403)
    publicacion = get_object_or_404(Publicacion, pk=publicacion_id)
    guardado = Guardado.objects.filter(usuario=request.user, publicacion=publicacion).first()
    saved = False
    if guardado:
        guardado.delete()
    else:
        Guardado.objects.create(usuario=request.user, publicacion=publicacion)
        saved = True
    return JsonResponse({"saved": saved})
