from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.views import View
from django.views.generic import TemplateView

from .models import RegistroEjemplo


class RegistroListPageView(LoginRequiredMixin, TemplateView):
    template_name = "registros/lista.html"


class RegistroDataView(LoginRequiredMixin, View):
    PAGE_SIZE_DEFAULT = 10
    PAGE_SIZE_MAX = 100
    ALLOWED_ORDERING = {
        "id": "id",
        "nombre": "nombre",
        "categoria": "categoria",
        "valor": "valor",
        "creado_en": "creado_en",
    }

    def get(self, request, *args, **kwargs):
        queryset = RegistroEjemplo.objects.all()

        search = request.GET.get("search", "").strip()
        if search:
            from django.db.models import Q
            queryset = queryset.filter(
                Q(nombre__icontains=search)
                | Q(categoria__icontains=search)
            )

        try:
            start = max(int(request.GET.get("start", 0)), 0)
        except ValueError:
            start = 0

        try:
            length = int(request.GET.get("length", self.PAGE_SIZE_DEFAULT))
        except ValueError:
            length = self.PAGE_SIZE_DEFAULT

        length = min(max(length, 1), self.PAGE_SIZE_MAX)

        order = request.GET.get("order", "id")
        direction = request.GET.get("direction", "desc")
        field = self.ALLOWED_ORDERING.get(order, "id")
        if direction == "asc":
            ordering = field
        else:
            ordering = f"-{field}"

        total = RegistroEjemplo.objects.count()
        filtered = queryset.count()

        rows = list(
            queryset.order_by(ordering)[start : start + length].values(
                "id", "nombre", "categoria", "valor", "activo", "creado_en"
            )
        )

        data = [
            {
                "id": row["id"],
                "nombre": row["nombre"],
                "categoria": row["categoria"],
                "valor": str(row["valor"]),
                "activo": row["activo"],
                "creado_en": row["creado_en"].strftime("%d/%m/%Y %H:%M"),
            }
            for row in rows
        ]

        return JsonResponse(
            {
                "data": data,
                "recordsTotal": total,
                "recordsFiltered": filtered,
            }
        )
