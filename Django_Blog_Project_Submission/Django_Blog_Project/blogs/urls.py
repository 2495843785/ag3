from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="blog-home"),
    path("posts/<int:pk>/", views.post_detail, name="blog-detail"),
    path("posts/new/", views.post_create, name="blog-create"),
    path("posts/<int:pk>/edit/", views.post_edit, name="blog-edit"),
    path("posts/<int:pk>/delete/", views.post_delete, name="blog-delete"),
    path("register/", views.register, name="register"),
]
