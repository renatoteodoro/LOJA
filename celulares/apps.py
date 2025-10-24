from django.apps import AppConfig  # Importa a classe AppConfig do Django para configurar aplicações.


class CelularesConfig(AppConfig):  # Define a configuração da aplicação 'celulares'.
    default_auto_field = 'django.db.models.BigAutoField'  # Define o tipo padrão de campo auto como BigAutoField.
    name = 'celulares'  # Define o nome da aplicação como 'celulares'.
