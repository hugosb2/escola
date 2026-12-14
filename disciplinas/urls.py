from django.urls import path

from . import views


urlpatterns = [
    path('cadastrar/', views.cadastrar, name='cadastrar_disciplinas'),
    path('listar/', views.listar, name='listar_disciplinas'),
    path('pesquisar/', views.pesquisar, name='pesquisar_disciplinas'),
    path('editar/<str:codigo>/', views.editar, name='editar_disciplinas'),
    path('excluir/<str:codigo>/', views.excluir, name='excluir_disciplinas'),
]
