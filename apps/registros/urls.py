from django.urls import path
from .views import RegistroListPageView, RegistroDataView

app_name = "registros"

urlpatterns = [
    path("", RegistroListPageView.as_view(), name="lista"),
    path("data/", RegistroDataView.as_view(), name="data"),
]
