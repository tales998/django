from django.urls import path
from . import views

urlpatterns = [
    path("", views.cadastrar, name="cadastrar_professores"),
    path("listar/", views.listar, name="listar_professores"),
    path("pesquisar/", views.pesquisar, name="pesquisar_professores"),
    path("atualizar/<int:id>/", views.atualizar, name="atualizar_professores"),
    path("deletar/<int:id>/", views.deletar, name="deletar_professores"),
]