
from django.contrib import admin
from .models import Post

# Administracion de publicaciones
class PostAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'estado', 'fecha_creacion')

admin.site.register(Post, PostAdmin)
