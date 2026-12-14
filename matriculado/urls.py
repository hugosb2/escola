from django.urls import path
from . import views

urlpatterns = [
    path('cadastrar/', views.cadastrar, name='cadastrar_matricula'),
    path('listar/', views.listar, name='listar_matricula'),
    path('pesquisar/', views.pesquisar, name='pesquisar_matricula'),
    path('editar/<int:matricula_id>/', views.editar, name='editar_matricula'),
    path('excluir/<int:matricula_id>/', views.excluir, name='excluir_matricula'),
]