from django.utils.deprecation import MiddlewareMixin

from apps.auditoria.services import registrar_evento


class SecurityHeadersMiddleware(MiddlewareMixin):
    def process_response(self, request, response):
        response["Permissions-Policy"] = (
            "camera=(), microphone=(), geolocation=(), payment=()"
        )
        response["Content-Security-Policy"] = (
            "default-src 'self'; "
            "base-uri 'self'; "
            "form-action 'self'; "
            "frame-ancestors 'none'; "
            "object-src 'none'; "
            "img-src 'self' data:; "
            "style-src 'self' https://cdn.jsdelivr.net; "
            "script-src 'self' https://cdn.jsdelivr.net; "
            "font-src 'self' https://cdn.jsdelivr.net"
        )
        return response


class AuditRequestMiddleware(MiddlewareMixin):
    """
    Registra únicamente métodos que cambian datos.
    Las vistas pueden registrar detalles más específicos.
    """

    def process_response(self, request, response):
        if (
            getattr(request, "user", None)
            and request.user.is_authenticated
            and request.method in {"POST", "PUT", "PATCH", "DELETE"}
            and response.status_code < 400
            and request.path != "/usuarios/logout/"
        ):
            registrar_evento(
                request=request,
                accion=f"{request.method} {request.path}",
                descripcion="Solicitud modificadora procesada correctamente.",
            )
        return response
