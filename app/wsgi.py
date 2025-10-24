"""
WSGI config for app project.  # Define a configuração WSGI para o projeto app.

It exposes the WSGI callable as a module-level variable named ``application``.  # Expõe o callable WSGI como uma variável de módulo chamada 'application'.

For more information on this file, see  # Para mais informações sobre este arquivo, veja
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/  # https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os  # Importa o módulo os para manipulação de variáveis de ambiente.

from django.core.wsgi import get_wsgi_application  # Importa a função get_wsgi_application do Django para obter a aplicação WSGI.

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')  # Define a variável de ambiente DJANGO_SETTINGS_MODULE para 'app.settings' se não estiver definida.

application = get_wsgi_application()  # Cria e atribui a aplicação WSGI à variável application.
