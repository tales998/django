from django.urls import path
from . import views

urlpatterns = [
    path("", views.cadastrar, name="cadastrar_alunos"),
    path("listar/", views.listar, name="listar_alunos"),
    path("pesquisar/", views.pesquisar, name="pesquisar_alunos"),
    path("atualizar/<int:id>/", views.atualizar, name="atualizar_aluno"),
    path("deletar/<int:id>/", views.deletar, name="deletar_aluno"),
]