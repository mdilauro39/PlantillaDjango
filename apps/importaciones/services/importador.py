from decimal import Decimal, InvalidOperation
from hashlib import sha256
from pathlib import Path

import pandas as pd
from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from apps.auditoria.services import registrar_evento
from apps.registros.models import RegistroEjemplo

REQUIRED_COLUMNS = {"NOMBRE", "CATEGORIA", "VALOR"}


def calcular_sha256(uploaded_file):
    digest = sha256()
    uploaded_file.seek(0)
    for chunk in uploaded_file.chunks():
        digest.update(chunk)
    uploaded_file.seek(0)
    return digest.hexdigest()


def leer_dataframe(uploaded_file):
    extension = Path(uploaded_file.name).suffix.lower()

    if extension == ".xlsx":
        return pd.read_excel(uploaded_file, engine="openpyxl")

    if extension == ".csv":
        return pd.read_csv(
            uploaded_file,
            encoding="utf-8-sig",
            sep=None,
            engine="python",
        )

    raise ValidationError("Extensión no soportada.")


def normalizar_dataframe(df):
    df = df.copy()
    df.columns = [
        str(column).strip().upper()
        for column in df.columns
    ]
    return df


def validar_dataframe(df):
    df = normalizar_dataframe(df)

    faltantes = REQUIRED_COLUMNS - set(df.columns)
    if faltantes:
        raise ValidationError(
            "Faltan columnas obligatorias: " + ", ".join(sorted(faltantes))
        )

    if df.empty:
        raise ValidationError("El archivo no contiene registros.")

    errores = []

    for index, row in df.iterrows():
        fila = index + 2
        nombre = str(row.get("NOMBRE", "")).strip()
        categoria = str(row.get("CATEGORIA", "")).strip()
        valor = row.get("VALOR")

        if not nombre or nombre.lower() == "nan":
            errores.append(f"Fila {fila}: NOMBRE es obligatorio.")

        if not categoria or categoria.lower() == "nan":
            errores.append(f"Fila {fila}: CATEGORIA es obligatoria.")

        try:
            numero = float(valor)
            if numero < 0:
                errores.append(f"Fila {fila}: VALOR no puede ser negativo.")
        except (TypeError, ValueError):
            errores.append(f"Fila {fila}: VALOR debe ser numérico.")

    if errores:
        raise ValidationError(errores[:50])

    return df


@transaction.atomic
def procesar_archivo(*, uploaded_file, usuario, request=None):
    digest = calcular_sha256(uploaded_file)

    from apps.importaciones.models import ArchivoImportacion

    if ArchivoImportacion.objects.filter(sha256=digest).exists():
        raise ValidationError("Ese archivo ya fue importado anteriormente.")

    df = validar_dataframe(leer_dataframe(uploaded_file))

    registro = ArchivoImportacion.objects.create(
        nombre_original=Path(uploaded_file.name).name,
        archivo=uploaded_file,
        sha256=digest,
        extension=Path(uploaded_file.name).suffix.lower(),
        tamano=uploaded_file.size,
        filas=len(df),
        estado=ArchivoImportacion.Estado.PENDIENTE,
        usuario=usuario,
    )

    objetos = []
    for _, row in df.iterrows():
        objetos.append(
            RegistroEjemplo(
                nombre=str(row["NOMBRE"]).strip(),
                categoria=str(row["CATEGORIA"]).strip(),
                valor=Decimal(str(row["VALOR"])),
                activo=True,
            )
        )

    RegistroEjemplo.objects.bulk_create(objetos)

    registro.estado = ArchivoImportacion.Estado.PROCESADO
    registro.procesado_en = timezone.now()
    registro.save(update_fields=["estado", "procesado_en"])

    registrar_evento(
        request=request,
        accion="IMPORTACION",
        modelo="ArchivoImportacion",
        objeto_id=registro.pk,
        descripcion=(
            f"Importado {registro.nombre_original}; "
            f"{registro.filas} filas; SHA-256 {registro.sha256}."
        ),
    )

    return registro
