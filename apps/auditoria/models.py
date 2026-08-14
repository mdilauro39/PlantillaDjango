from django.conf import settings
from django.db import models


class EventoAuditoria(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="eventos_auditoria",
    )
    accion = models.CharField(max_length=120)
    modelo = models.CharField(max_length=120, blank=True)
    objeto_id = models.CharField(max_length=80, blank=True)
    descripcion = models.TextField(blank=True)
    ip = models.GenericIPAddressField(null=True, blank=True)
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-fecha"]
        indexes = [
            models.Index(fields=["-fecha"]),
            models.Index(fields=["usuario", "-fecha"]),
            models.Index(fields=["accion", "-fecha"]),
        ]

    def __str__(self):
        return f"{self.fecha:%Y-%m-%d %H:%M} - {self.accion}"
