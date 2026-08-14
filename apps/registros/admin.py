from django.contrib import admin
from .models import RegistroEjemplo

@admin.register(RegistroEjemplo)
class RegistroEjemploAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "categoria", "valor", "activo", "creado_en")
    list_filter = ("activo", "categoria")
    search_fields = ("nombre", "categoria")
