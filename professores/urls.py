from django.urls import path
from . import views
urlpatterns = [
    path("cadastrar/", views.cadastrar, name="cadastrar_professores"),
    path("listar/", views.listar, name="listar_professores"),
    path("pesquisar/", views.pesquisar, name="pesquisar_professores"),
    path("editar/<str:siape>/", views.editar, name="editar_professor"),
    path("excluir/<str:siape>/", views.excluir, name="excluir_professor"),
]
