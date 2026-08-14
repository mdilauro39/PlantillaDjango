from django.conf import settings
from django.db import models


def archivo_upload_path(instance, filename):
    return f"importaciones/{instance.subido_en:%Y/%m}/{filename}"


class ArchivoImportacion(models.Model):
    class Estado(models.TextChoices):
        PENDIENTE = "PENDIENTE", "Pendiente"
        PROCESADO = "PROCESADO", "Procesado"
        ERROR = "ERROR", "Error"

    nombre_original = models.CharField(max_length=255)
    archivo = models.FileField(upload_to=archivo_upload_path)
    sha256 = models.CharField(max_length=64, unique=True)
    extension = models.CharField(max_length=10)
    tamano = models.PositiveBigIntegerField()
    filas = models.PositiveIntegerField(default=0)
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.PENDIENTE,
    )
    errores = models.JSONField(default=list, blank=True)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="archivos_importados",
    )
    subido_en = models.DateTimeField(auto_now_add=True)
    procesado_en = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-subido_en"]
        indexes = [
            models.Index(fields=["-subido_en"]),
            models.Index(fields=["estado", "-subido_en"]),
        ]

    def __str__(self):
        return self.nombre_original
