
from django.shortcuts import render
from .models import Post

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

