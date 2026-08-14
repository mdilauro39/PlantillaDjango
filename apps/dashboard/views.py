from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

from apps.auditoria.models import EventoAuditoria
from apps.importaciones.models import ArchivoImportacion
from apps.registros.models import RegistroEjemplo


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "dashboard/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            total_registros=RegistroEjemplo.objects.count(),
            total_archivos=ArchivoImportacion.objects.count(),
            total_auditoria=EventoAuditoria.objects.count(),
        )
        return context
