from .models import EventoAuditoria


def obtener_ip(request):
    if not request:
        return None

    # X-Forwarded-For solo debe confiarse cuando el reverse proxy está
    # correctamente configurado y controlado.
    forwarded = request.META.get("HTTP_X_FORWARDED_FOR")
    if forwarded:
        return forwarded.split(",")[0].strip()

    return request.META.get("REMOTE_ADDR")


def registrar_evento(
    request=None,
    accion="",
    descripcion="",
    modelo="",
    objeto_id="",
):
    usuario = None
    if request is not None and getattr(request, "user", None):
        if request.user.is_authenticated:
            usuario = request.user

    return EventoAuditoria.objects.create(
        usuario=usuario,
        accion=accion[:120],
        descripcion=descripcion,
        modelo=modelo[:120],
        objeto_id=str(objeto_id)[:80] if objeto_id else "",
        ip=obtener_ip(request),
    )
