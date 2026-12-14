from django.urls import path
from . import views

urlpatterns = [
    path("cadastrar/", views.cadastrar, name="cadastrar_livros"),
    path("listar/", views.listar, name="listar_livros"),
    path("pesquisar/", views.pesquisar, name="pesquisar_livros"),
    path("editar/<str:codigo>/", views.editar, name="editar_livros"),
    path("excluir/<str:codigo>/", views.excluir, name="excluir_livros"),
]
