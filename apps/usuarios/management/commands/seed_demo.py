from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand

from apps.registros.models import RegistroEjemplo


class Command(BaseCommand):
    help = "Crea grupos/permisos y algunos registros de demostración."

    def handle(self, *args, **options):
        permisos = {
            "auditoria": [
                "view_eventoauditoria",
            ],
            "registros": [
                "view_registroejemplo",
            ],
            "importaciones": [
                "add_archivoimportacion",
                "view_archivoimportacion",
            ],
        }

        for grupo_nombre, codigos in permisos.items():
            group, _ = Group.objects.get_or_create(name=grupo_nombre.title())

            for codigo in codigos:
                app_label = "auditoria" if grupo_nombre == "auditoria" else grupo_nombre
                permission = Permission.objects.filter(
                    codename=codigo,
                    content_type__app_label=app_label,
                ).first()

                if permission:
                    group.permissions.add(permission)

        if not RegistroEjemplo.objects.exists():
            RegistroEjemplo.objects.bulk_create(
                [
                    RegistroEjemplo(nombre="Programa A", categoria="General", valor=1000),
                    RegistroEjemplo(nombre="Programa B", categoria="Especial", valor=2500.50),
                    RegistroEjemplo(nombre="Programa C", categoria="General", valor=780),
                    RegistroEjemplo(nombre="Programa D", categoria="Interno", valor=3500),
                    RegistroEjemplo(nombre="Programa E", categoria="Especial", valor=1200),
                ]
            )

        self.stdout.write(self.style.SUCCESS("Datos demo creados correctamente."))
