
# Linha vazia inicial.

from django.contrib import admin  # Importa o módulo admin do Django.
from django.urls import path  # Importa a função path para definir URLs.
from django.conf import settings  # Importa as configurações do Django.
from django.conf.urls.static import static  # Importa a função static para servir arquivos estáticos em desenvolvimento.
from django.urls import include  # Importa a função include para incluir URLs de outras aplicações.

urlpatterns = [  # Lista de padrões de URL para o projeto.
    path('admin/', admin.site.urls),  # URL para o painel de administração do Django.
    path('', include('celulares.urls')),  # Inclui as URLs da aplicação 'celulares' na raiz.
]


if settings.DEBUG:  # Se estiver em modo de debug,
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)  # Adiciona URLs para servir arquivos de mídia.
