
## Preentrega 10 - CRUD e imágenes

En esta preentrega agregué nuevas funciones a mi Blog de Paz.

### Funcionalidades
- Crear publicaciones con o sin imagen.
- Ver el detalle de las publicaciones.
- Editar publicaciones existentes.
- Eliminar publicaciones con confirmación.
- Subir y mostrar imágenes.

### Tecnologías utilizadas
Python, Django, HTML, CSS, SQLite y Pillow.

### Formularios
Utilicé ModelForm de Django para crear y editar publicaciones.

### Imágenes
Configuré MEDIA_URL y MEDIA_ROOT para guardar las imágenes en media/posts/.

### Cómo ejecutar el proyecto
1. Instalar las dependencias: `python -m pip install -r requirements.txt`
2. Aplicar las migraciones: `python manage.py migrate`
3. Iniciar el servidor: `python manage.py runserver`
4. Abrir http://127.0.0.1:8000/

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
