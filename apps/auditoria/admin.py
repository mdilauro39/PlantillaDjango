from django.contrib import admin
from .models import EventoAuditoria

@admin.register(EventoAuditoria)
class EventoAuditoriaAdmin(admin.ModelAdmin):
    list_display = ("fecha", "usuario", "accion", "modelo", "objeto_id", "ip")
    list_filter = ("accion", "fecha")
    search_fields = ("usuario__username", "accion", "descripcion", "ip")
    readonly_fields = [field.name for field in EventoAuditoria._meta.fields]
