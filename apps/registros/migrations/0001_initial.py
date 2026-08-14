from django.db import migrations, models
from decimal import Decimal


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="RegistroEjemplo",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre", models.CharField(max_length=150)),
                ("categoria", models.CharField(max_length=100)),
                ("valor", models.DecimalField(decimal_places=2, default=Decimal("0"), max_digits=14)),
                ("activo", models.BooleanField(default=True)),
                ("creado_en", models.DateTimeField(auto_now_add=True)),
                ("actualizado_en", models.DateTimeField(auto_now=True)),
            ],
            options={
                "ordering": ["-id"],
                "indexes": [
                    models.Index(fields=["nombre"], name="registros_reg_nombre_idx"),
                    models.Index(fields=["categoria"], name="registros_reg_categ_idx"),
                    models.Index(fields=["-creado_en"], name="registros_reg_creado_idx"),
                ],
            },
        ),
    ]
