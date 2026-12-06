from django.urls import path
from . import views

urlpatterns = [
    path("", views.cadastrar_livros, name="cadastrar_livros"),
    path("listar/", views.listar, name="listar_livros"),
    path("pesquisar/", views.pesquisar, name="pesquisar_livros"),
    path("atualizar/<int:id>/", views.atualizar, name="atualizar_livros"),
    path("deletar/<int:id>/", views.deletar, name="deletar_livros"),
]