from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="EventoAuditoria",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("accion", models.CharField(max_length=120)),
                ("modelo", models.CharField(blank=True, max_length=120)),
                ("objeto_id", models.CharField(blank=True, max_length=80)),
                ("descripcion", models.TextField(blank=True)),
                ("ip", models.GenericIPAddressField(blank=True, null=True)),
                ("fecha", models.DateTimeField(auto_now_add=True)),
                ("usuario", models.ForeignKey(
                    blank=True,
                    null=True,
                    on_delete=django.db.models.deletion.SET_NULL,
                    related_name="eventos_auditoria",
                    to=settings.AUTH_USER_MODEL,
                )),
            ],
            options={
                "ordering": ["-fecha"],
                "indexes": [
                    models.Index(fields=["-fecha"], name="auditoria_event_fecha_idx"),
                    models.Index(fields=["usuario", "-fecha"], name="auditoria_event_usuario_idx"),
                    models.Index(fields=["accion", "-fecha"], name="auditoria_event_accion_idx"),
                ],
            },
        ),
    ]
