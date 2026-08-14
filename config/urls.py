from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.dashboard.urls")),
    path("usuarios/", include("apps.usuarios.urls")),
    path("registros/", include("apps.registros.urls")),
    path("importaciones/", include("apps.importaciones.urls")),
    path("auditoria/", include("apps.auditoria.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
