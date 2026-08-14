from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import ValidationError
from django.views.generic import FormView, ListView

from .forms import ArchivoImportacionForm
from .models import ArchivoImportacion
from .services.importador import procesar_archivo


class ImportacionListView(LoginRequiredMixin, ListView):
    model = ArchivoImportacion
    template_name = "importaciones/lista.html"
    context_object_name = "archivos"
    paginate_by = 20


class ImportacionCreateView(LoginRequiredMixin, FormView):
    template_name = "importaciones/cargar.html"
    form_class = ArchivoImportacionForm
    success_url = "/importaciones/"

    def form_valid(self, form):
        try:
            registro = procesar_archivo(
                uploaded_file=form.cleaned_data["archivo"],
                usuario=self.request.user,
                request=self.request,
            )
        except ValidationError as exc:
            if hasattr(exc, "messages"):
                for error in exc.messages:
                    form.add_error("archivo", error)
            else:
                form.add_error("archivo", str(exc))
            return self.form_invalid(form)

        messages.success(
            self.request,
            f"Archivo importado correctamente: {registro.filas} filas.",
        )
        return super().form_valid(form)
