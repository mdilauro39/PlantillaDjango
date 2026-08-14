from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView

from .models import EventoAuditoria


class AuditoriaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = EventoAuditoria
    template_name = "auditoria/lista.html"
    context_object_name = "eventos"
    paginate_by = 25
    permission_required = "auditoria.view_eventoauditoria"
    raise_exception = True
