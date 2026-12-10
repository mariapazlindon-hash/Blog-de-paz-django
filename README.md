## Preentrega 9 - Modelos y Admin

En esta entrega se agrego el modelo Post para guardar publicaciones en una base de datos SQLite.
El modelo tiene titulo, contenido, autor, fecha de creacion y estado.

### Como utilizar el administrador

1. Instalar las dependencias con `pip install -r requirements.txt`.
2. Ejecutar `python manage.py migrate`.
3. Crear un superusuario con `python manage.py createsuperuser`.
4. Iniciar el servidor con `python manage.py runserver`.
5. Entrar a `http://127.0.0.1:8000/admin/`.
6. Iniciar sesion y agregar publicaciones desde la seccion Posts.

### Publicaciones

Las publicaciones se guardan en la base de datos y se administran desde Django Admin.
La pagina `/publicaciones/` muestra solamente los posts con estado Publicado, utilizando el ORM de Django.

Preentrega 8 - Blog de Paz.
Blog Django

## Cambios de la Preentrega 8

Se agregaron dos paginas web: Inicio y Acerca de.

El proyecto utiliza templates HTML, vistas de Django, rutas y estilos CSS.

El diseño tiene fondo blanco, tonos rosa claro y botones rosas para navegar entre las paginas.

**Autora:** Paz Lindon

## Descripcion
Proyecto base de un blog web desarrollado con Python y Django.

## Estructura
- blog_project: configuracion principal de Django.
- posts: aplicacion del blog.
- manage.py: archivo para ejecutar el proyecto.
- requirements.txt: dependencias necesarias.
- .gitignore: archivos que no se suben a GitHub.

## Instalacion

1. Clonar el repositorio:

git clone https://github.com/mariapazlindon-hash/Blog-de-paz-django.git
cd Blog-de-paz-django

2. Entrar a la carpeta del proyecto:

cd preentrega-7-blog-django

3. Crear el entorno virtual:

python3 -m venv venv

4. Activar el entorno virtual en Mac:

source venv/bin/activate

5. Instalar las dependencias:

pip install -r requirements.txt

6. Ejecutar el servidor:

python manage.py runserver

7. Abrir en el navegador:

http://127.0.0.1:8000/

## Aplicacion principal
La aplicacion posts sera utilizada para administrar las publicaciones del blog.
