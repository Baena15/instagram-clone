from django.urls import path, include

app_name = "posts"

urlpatterns = [
    path("", include("posts.urls.post_url", namespace="post")),
]
