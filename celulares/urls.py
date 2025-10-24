from . import views  # Importa o módulo views do aplicativo atual.
from django.urls import path  # Importa a função path do Django para definir URLs.

urlpatterns = [  # Lista de padrões de URL para a aplicação celulares.
    path('', views.home_view, name='home'),  # URL para a página inicial, chama a view home_view.
    path('listar/', views.celulares_view, name='listar'),  # URL para listar celulares, chama a view celulares_view.
    path('detalhe/<int:pk>/', views.detalhe_view, name='detalhe'),  # URL para detalhe de um celular específico, com parâmetro pk (chave primária).
    path('cadastrar/', views.cadastrar_view, name='cadastrar'),  # URL para cadastrar um novo celular, chama a view cadastrar_view.
    path('editar/<int:pk>/', views.editar_view, name='editar'),  # URL para editar um celular específico, com parâmetro pk.
    path('excluir/<int:pk>/', views.excluir_view, name='excluir'),  # URL para excluir um celular específico, com parâmetro pk.
    
    
]