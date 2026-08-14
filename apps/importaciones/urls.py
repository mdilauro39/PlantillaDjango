from django.urls import path

from .views import ImportacionCreateView, ImportacionListView

app_name = "importaciones"

urlpatterns = [
    path("", ImportacionListView.as_view(), name="lista"),
    path("cargar/", ImportacionCreateView.as_view(), name="cargar"),
]
