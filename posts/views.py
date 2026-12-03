from django.shortcuts import render

# Create your views here.

from django.shortcuts import render

# Pagina de inicio
def inicio(request):
    return render(request, 'posts/inicio.html')

# Pagina acerca de
def acerca(request):
    return render(request, 'posts/acerca.html')
