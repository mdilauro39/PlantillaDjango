from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

import apps.importaciones.models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="ArchivoImportacion",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre_original", models.CharField(max_length=255)),
                ("archivo", models.FileField(upload_to=apps.importaciones.models.archivo_upload_path)),
                ("sha256", models.CharField(max_length=64, unique=True)),
                ("extension", models.CharField(max_length=10)),
                ("tamano", models.PositiveBigIntegerField()),
                ("filas", models.PositiveIntegerField(default=0)),
                ("estado", models.CharField(
                    choices=[
                        ("PENDIENTE", "Pendiente"),
                        ("PROCESADO", "Procesado"),
                        ("ERROR", "Error"),
                    ],
                    default="PENDIENTE",
                    max_length=20,
                )),
                ("errores", models.JSONField(blank=True, default=list)),
                ("subido_en", models.DateTimeField(auto_now_add=True)),
                ("procesado_en", models.DateTimeField(blank=True, null=True)),
                ("usuario", models.ForeignKey(
                    on_delete=django.db.models.deletion.PROTECT,
                    related_name="archivos_importados",
                    to=settings.AUTH_USER_MODEL,
                )),
            ],
            options={
                "ordering": ["-subido_en"],
                "indexes": [
                    models.Index(fields=["-subido_en"], name="import_arch_subido_idx"),
                    models.Index(fields=["estado", "-subido_en"], name="import_arch_estado_idx"),
                ],
            },
        ),
    ]
