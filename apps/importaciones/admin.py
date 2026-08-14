from django.contrib import admin
from .models import ArchivoImportacion

@admin.register(ArchivoImportacion)
class ArchivoImportacionAdmin(admin.ModelAdmin):
    list_display = (
        "id", "nombre_original", "extension", "tamano",
        "filas", "estado", "usuario", "subido_en"
    )
    list_filter = ("estado", "extension", "subido_en")
    search_fields = ("nombre_original", "sha256", "usuario__username")
    readonly_fields = [field.name for field in ArchivoImportacion._meta.fields]
