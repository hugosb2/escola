
from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('alunos/', include('alunos.urls')),
    path('professores/', include('professores.urls')),
    path('livros/', include('livros.urls')),
    path('disciplinas/', include('disciplinas.urls')),
    path('matriculado/', include('matriculado.urls')),
]
