from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import BlogPostForm
from .models import BlogPost


def home(request):
    posts = BlogPost.objects.select_related("author").all()
    return render(request, "blogs/home.html", {"posts": posts})


def post_detail(request, pk):
    post = get_object_or_404(BlogPost.objects.select_related("author"), pk=pk)
    return render(request, "blogs/detail.html", {"post": post})

@login_required
def post_create(request):
    if request.method == "POST":
        form = BlogPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user  # Never accept author identity from submitted form data.
            post.save()
            messages.success(request, "文章发布成功。")
            return redirect(post)
    else:
        form = BlogPostForm()
    return render(request, "blogs/post_form.html", {"form": form, "page_title": "发布文章"})

@login_required
def post_edit(request, pk):
    # Filtering by author enforces ownership before the form is processed.
    post = get_object_or_404(BlogPost, pk=pk, author=request.user)
    if request.method == "POST":
        form = BlogPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "文章修改成功。")
            return redirect(post)
    else:
        form = BlogPostForm(instance=post)
    return render(request, "blogs/post_form.html", {"form": form, "page_title": "编辑文章", "post": post})

@login_required
def post_delete(request, pk):
    post = get_object_or_404(BlogPost, pk=pk, author=request.user)
    if request.method == "POST":
        post.delete()
        messages.success(request, "文章已删除。")
        return redirect("blog-home")
    return render(request, "blogs/confirm_delete.html", {"post": post})


def register(request):
    if request.user.is_authenticated:
        return redirect("blog-home")
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "注册成功，欢迎加入！")
            return redirect("blog-home")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})
