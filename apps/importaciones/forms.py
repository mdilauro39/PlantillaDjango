from django import forms

from core.validators import validar_archivo_seguro


class ArchivoImportacionForm(forms.Form):
    archivo = forms.FileField(
        label="Archivo",
        help_text="CSV o XLSX. Tamaño máximo configurable.",
    )

    def clean_archivo(self):
        archivo = self.cleaned_data["archivo"]
        validar_archivo_seguro(archivo)
        return archivo
