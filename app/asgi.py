"""
ASGI config for app project.  # Define a configuração ASGI para o projeto app.

It exposes the ASGI callable as a module-level variable named ``application``.  # Expõe o callable ASGI como uma variável de módulo chamada 'application'.

For more information on this file, see  # Para mais informações sobre este arquivo, veja
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/  # https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os  # Importa o módulo os para manipulação de variáveis de ambiente.

from django.core.asgi import get_asgi_application  # Importa a função get_asgi_application do Django para obter a aplicação ASGI.

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')  # Define a variável de ambiente DJANGO_SETTINGS_MODULE para 'app.settings' se não estiver definida.

application = get_asgi_application()  # Cria e atribui a aplicação ASGI à variável application.
