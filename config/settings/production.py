from .base import *

DEBUG = False

if not ALLOWED_HOSTS:
    raise RuntimeError("DJANGO_ALLOWED_HOSTS debe estar configurado en producción.")

if SECRET_KEY.startswith("cambiar-"):
    raise RuntimeError("Cambiar DJANGO_SECRET_KEY antes de producción.")

CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
