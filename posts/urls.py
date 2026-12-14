
from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('acerca/', views.acerca, name='acerca'),
    path('publicaciones/', views.lista_posts, name='lista_posts'),
    path('publicaciones/crear/', views.crear_post, name='crear_post'),
    path('publicaciones/<int:id>/', views.detalle_post, name='detalle_post'),
    path('publicaciones/<int:id>/editar/', views.editar_post, name='editar_post'),
    path('publicaciones/<int:id>/eliminar/', views.eliminar_post, name='eliminar_post'),
]
