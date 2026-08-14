from decimal import Decimal
from django.db import models


class RegistroEjemplo(models.Model):
    nombre = models.CharField(max_length=150)
    categoria = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0"))
    activo = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-id"]
        indexes = [
            models.Index(fields=["nombre"]),
            models.Index(fields=["categoria"]),
            models.Index(fields=["-creado_en"]),
        ]

    def __str__(self):
        return self.nombre
