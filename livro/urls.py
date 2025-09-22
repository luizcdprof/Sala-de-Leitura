from django.urls import path
from . import views

urlpatterns = [
    path('cadastrar/', views.livro_cadastrar, name='livro_cadastrar'),
    path('atualizar/<int:id>/', views.livro_atualizar, name='livro_atualizar'),
    path('exibir/<int:id>/', views.livro_exibir, name='livro_exibir'),
    path('listar/', views.livro_listar, name='livro_listar'),
    path('excluir/<int:id>/', views.livro_excluir, name='livro_excluir'),
    # path('local/cadastrar/', views.turma_cadastrar, name='turma_cadastrar'),
    #path('local/editar/<int:id>/', views.turma_editar, name='turma_editar'),
    #path('local/excluir/<int:id>/', views.turma_excluir, name='turma_excluir'),
    #path('local/listar/', views.turma_listar, name='turma_listar'),
]