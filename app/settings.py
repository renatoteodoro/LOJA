# Linha vazia inicial.

import os  # Importa o módulo os para operações do sistema operacional.
from pathlib import Path  # Importa Path do pathlib para manipulação de caminhos de arquivos.

# Build paths inside the project like this: BASE_DIR / 'subdir'.  # Constrói caminhos dentro do projeto assim: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent  # Define BASE_DIR como o diretório pai do pai do arquivo atual, resolvendo o caminho absoluto.


# Quick-start development settings - unsuitable for production  # Configurações rápidas de desenvolvimento - inadequadas para produção
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/  # Veja https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!  # AVISO DE SEGURANÇA: mantenha a chave secreta usada em produção secreta!
SECRET_KEY = 'django-insecure-!c=zuzir2^&dbjydn697z7qs&lpnbysri-r#t003fjpxdqel+p'  # Define a chave secreta para o Django (insegura para produção).

# SECURITY WARNING: don't run with debug turned on in production!  # AVISO DE SEGURANÇA: não execute com debug ativado em produção!
DEBUG = True  # Ativa o modo de debug (True para desenvolvimento, False para produção).

ALLOWED_HOSTS = []  # Lista de hosts permitidos (vazia para desenvolvimento).


# Application definition  # Definição da aplicação

INSTALLED_APPS = [  # Lista de aplicações instaladas no projeto.
    'django.contrib.admin',  # Aplicação de administração do Django.
    'django.contrib.auth',  # Aplicação de autenticação do Django.
    'django.contrib.contenttypes',  # Aplicação de tipos de conteúdo do Django.
    'django.contrib.sessions',  # Aplicação de sessões do Django.
    'django.contrib.messages',  # Aplicação de mensagens do Django.
    'django.contrib.staticfiles',  # Aplicação de arquivos estáticos do Django.
    'celulares',  # Aplicação personalizada 'celulares'.
    'vendedores',  # Aplicação personalizada 'vendedores'.
]

MIDDLEWARE = [  # Lista de middlewares utilizados.
    'django.middleware.security.SecurityMiddleware',  # Middleware de segurança.
    'django.contrib.sessions.middleware.SessionMiddleware',  # Middleware de sessões.
    'django.middleware.common.CommonMiddleware',  # Middleware comum.
    'django.middleware.csrf.CsrfViewMiddleware',  # Middleware CSRF.
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # Middleware de autenticação.
    'django.contrib.messages.middleware.MessageMiddleware',  # Middleware de mensagens.
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # Middleware contra clickjacking.
]

ROOT_URLCONF = 'app.urls'  # Define o módulo de configuração de URLs raiz como 'app.urls'.

TEMPLATES = [  # Configuração dos templates.
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',  # Backend de templates do Django.
        'DIRS': [],  # Diretórios adicionais para templates (vazio).
        'APP_DIRS': True,  # Permite procurar templates em diretórios de aplicações.
        'OPTIONS': {
            'context_processors': [  # Processadores de contexto.
                'django.template.context_processors.request',  # Processador para requisições.
                'django.contrib.auth.context_processors.auth',  # Processador para autenticação.
                'django.contrib.messages.context_processors.messages',  # Processador para mensagens.
            ],
        },
    },
]

WSGI_APPLICATION = 'app.wsgi.application'  # Define a aplicação WSGI como 'app.wsgi.application'.


# Database  # Banco de dados
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases  # https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {  # Configuração dos bancos de dados.
    'default': {  # Configuração padrão do banco de dados.
        'ENGINE': 'django.db.backends.sqlite3',  # Motor do banco de dados SQLite3.
        'NAME': BASE_DIR / 'db.sqlite3',  # Nome do arquivo do banco de dados.
    }
}


# Password validation  # Validação de senha
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators  # https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [  # Lista de validadores de senha.
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',  # Validador de similaridade com atributos do usuário.
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',  # Validador de comprimento mínimo.
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',  # Validador de senhas comuns.
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',  # Validador de senhas numéricas.
    },
]


# Internationalization  # Internacionalização
# https://docs.djangoproject.com/en/5.2/topics/i18n/  # https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'pt-br'  # Define o código do idioma como português do Brasil.

TIME_ZONE = 'America/Sao_Paulo'  # Define o fuso horário como América/São Paulo.

USE_I18N = True  # Ativa internacionalização.

USE_TZ = True  # Ativa uso de fusos horários.


# Static files (CSS, JavaScript, Images)  # Arquivos estáticos (CSS, JavaScript, Imagens)
# https://docs.djangoproject.com/en/5.2/howto/static-files/  # https://docs.djangoproject.com/en/5.2/howto/static-files/


STATIC_URL = '/static/'  # URL para arquivos estáticos
STATICFILES_DIRS = [BASE_DIR / 'static']  # Diretórios adicionais de arquivos estáticos

# Default primary key field type  # Tipo de campo de chave primária padrão
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field  # https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'  # Define o tipo padrão de campo auto para BigAutoField.

MEDIA_URL = '/media/'  # URL para arquivos de mídia
MEDIA_ROOT = BASE_DIR / 'media'  # Diretório onde os arquivos de mídia serão armazenados


