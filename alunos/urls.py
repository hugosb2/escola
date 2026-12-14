from django.urls import path
from . import views
urlpatterns = [
    path("cadastrar/", views.cadastrar, name="cadastrar_alunos"),
    path("pesquisar/", views.pesquisar, name="pesquisar_alunos"),
    path("listar/", views.listar, name="listar_alunos"),
    path("editar/<str:matricula>/", views.editar, name="editar_alunos"),
    path("excluir/<str:matricula>/", views.excluir, name="excluir_alunos"),
]
