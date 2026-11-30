from django.urls import path

from . import views

urlpatterns = [
    path("", views.pagina),
    path("api/contas/", views.contas),
    path("api/contas/<int:id>/", views.conta_detalhe),
]
