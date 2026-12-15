
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm


# Pagina de inicio
def inicio(request):
    return render(request, 'posts/inicio.html')


# Pagina acerca de
def acerca(request):
    return render(request, 'posts/acerca.html')


# Lista de publicaciones
def lista_posts(request):
    posts = Post.objects.filter(estado='publicado').order_by('-fecha_creacion')
    return render(request, 'posts/lista_posts.html', {'posts': posts})


# Ver una publicacion
def detalle_post(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'posts/detalle_post.html', {'post': post})


# Crear una publicacion
@login_required
def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lista_posts')
    else:
        form = PostForm()

    return render(request, 'posts/post_form.html', {'form': form})


# Editar una publicacion
@login_required
def editar_post(request, id):
    post = get_object_or_404(Post, id=id)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('lista_posts')
    else:
        form = PostForm(instance=post)

    return render(request, 'posts/post_form.html', {'form': form})


# Eliminar una publicacion
@login_required
def eliminar_post(request, id):
    post = get_object_or_404(Post, id=id)

    if request.method == 'POST':
        post.delete()
        return redirect('lista_posts')

    return render(request, 'posts/post_confirm_delete.html', {'post': post})


