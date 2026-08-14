# Django Base Seguro y Modular

Proyecto base administrativo en Django con:

- Arquitectura modular por aplicaciones.
- Configuración separada para desarrollo y producción.
- Variables de entorno.
- Autenticación y grupos/permisos de Django.
- Auditoría de acciones.
- Carga segura de CSV/XLSX.
- Validación de tamaño, extensión y contenido.
- Procesamiento de archivos separado de las vistas.
- Tabla tipo DataTable con búsqueda, ordenamiento y paginación server-side.
- Bootstrap 5 mediante CDN con SRI.
- WhiteNoise para archivos estáticos.
- Tests básicos.

## Requisitos

El proyecto usa Django 6.0.8 y requiere Python 3.12, 3.13 o 3.14.

## Instalación

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env

python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
python manage.py collectstatic --noinput
python manage.py runserver
```

Abrir:

- `/` Dashboard
- `/usuarios/login/` Login
- `/registros/` Tabla
- `/importaciones/` Importaciones
- `/auditoria/` Auditoría
- `/admin/` Administración

Usuario demo: crear un superusuario y luego ejecutar `seed_demo`.

## Archivo de ejemplo

La importación espera estas columnas:

```text
NOMBRE,CATEGORIA,VALOR
Programa A,General,1000.50
Programa B,Especial,2500
```

También acepta XLSX con esas columnas.

## Producción

Usar `config.settings.production`:

```bash
DJANGO_SETTINGS_MODULE=config.settings.production gunicorn config.wsgi:application
```

No utilizar `runserver` en producción.

Para producción se recomienda PostgreSQL en lugar de SQLite.

## Seguridad

La configuración productiva activa cookies seguras, redirección HTTPS, HSTS y otras cabeceras. Ajustar `DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_TRUSTED_ORIGINS` y HTTPS según el despliegue real.
