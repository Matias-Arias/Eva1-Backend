Taller Mecánico Django

###Descripción###

Aplicación web desarrollada en Django para la gestión de un taller mecánico.  
Permite administrar las siguientes entidades:

    Mecánico: nombre, contacto y especialidad.

    Vehículo: patente (única), modelo, año y dueño.
    El año del vehículo no puede ser mayor al año actual (validación incluida).

    Procedimiento: nombre, descripción, asociado a un mecánico y un vehículo.

Toda la gestión se realiza a través del Django Admin, sin necesidad de crear vistas adicionales.

Requisitos

    Python 3.x
    Django 4.x 

###Instalación y ejecución###

Clonar el repositorio

    git clone <link_del_repositorio>
    cd taller_mecanico

Instalar dependencias

    pip install django

Aplicar migraciones

    python manage.py makemigrations
    python manage.py migrate


Crear superusuario (administrador)

    python manage.py createsuperuser
    Sigue las instrucciones y guarda el usuario y contraseña.
        Username (leave blank to use ''): 
        Email address: 
        Password:
        Password (again):

Ejecutar servidor

    python manage.py runserver


Acceder al Django Admin

    URL: http://127.0.0.1:8000/admin/

Inicia sesión con el superusuario creado.

        Username: Admin
        Password: 1234

    Desde allí podrás crear, listar, modificar y eliminar Mecánicos, Vehículos y Procedimientos.

Notas

    *La aplicación utiliza SQLite por defecto, no se requiere configuración adicional de base de datos.
    **La validación del año del vehículo se realiza automáticamente usando MaxValueValidator.
    ***Admin configurado con:
        list_display
        search_fields
        list_filter
    ****No se crearon vistas públicas; toda la gestión se hace a través de Django Admin.