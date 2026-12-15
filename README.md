
## Preentrega 11 - Autenticación y perfiles

En esta preentrega agregué un sistema de usuarios a mi Blog de Paz.

### Funcionalidades

- Registro de nuevos usuarios.
- Inicio y cierre de sesión.
- Perfil de usuario con biografía y avatar.
- Edición de biografía, página web y foto de perfil.
- Protección de las publicaciones mediante login_required.
- Menú que cambia según si el usuario inició sesión.

### Modelo Perfil

Creé una aplicación llamada accounts.

El modelo Perfil está relacionado con User mediante OneToOneField.

Cada usuario tiene un único perfil con biografía, enlace web y avatar.

El perfil se crea al registrar un usuario.

### Seguridad

Solamente los usuarios autenticados pueden crear, editar y eliminar publicaciones.

Los visitantes pueden ver el listado y el detalle de los posts.

### Imágenes

Los avatares se guardan en media/avatares/.

Para subir imágenes se utiliza request.FILES.

### Cómo ejecutar el proyecto

1. Instalar las dependencias:
   python -m pip install -r requirements.txt

2. Aplicar las migraciones:
   python manage.py migrate

3. Iniciar el servidor:
   python manage.py runserver

4. Abrir el blog:
   http://127.0.0.1:8000/


# Preentrega 7 - Blog Django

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

git clone https://github.com/mariapazlindon-hash/preentrega-7-blog-django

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
