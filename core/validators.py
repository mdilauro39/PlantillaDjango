from pathlib import Path
import zipfile

from django.core.exceptions import ValidationError
from django.conf import settings

ALLOWED_EXTENSIONS = {".csv", ".xlsx"}


def validar_archivo_seguro(uploaded_file):
    if uploaded_file.size > settings.MAX_UPLOAD_SIZE:
        raise ValidationError(
            f"El archivo supera el límite permitido de {settings.MAX_UPLOAD_SIZE // (1024 * 1024)} MB."
        )

    extension = Path(uploaded_file.name).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise ValidationError("Tipo de archivo no permitido. Use CSV o XLSX.")

    uploaded_file.seek(0)
    initial = uploaded_file.read(16)
    uploaded_file.seek(0)

    if extension == ".xlsx":
        if not zipfile.is_zipfile(uploaded_file):
            raise ValidationError("El archivo XLSX no es un ZIP válido.")
        uploaded_file.seek(0)
        try:
            with zipfile.ZipFile(uploaded_file) as zf:
                names = set(zf.namelist())
                if "[Content_Types].xml" not in names or "xl/workbook.xml" not in names:
                    raise ValidationError("El archivo no parece ser un XLSX válido.")
        except zipfile.BadZipFile as exc:
            raise ValidationError("El XLSX está dañado.") from exc

    if extension == ".csv":
        if b"\x00" in initial:
            raise ValidationError("El CSV contiene bytes no válidos.")

    uploaded_file.seek(0)
