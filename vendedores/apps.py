from django.apps import AppConfig  # Importa a classe AppConfig do Django para configurar aplicações.


class VendedoresConfig(AppConfig):  # Define a configuração da aplicação 'vendedores'.
    default_auto_field = 'django.db.models.BigAutoField'  # Define o tipo padrão de campo auto como BigAutoField.
    name = 'vendedores'  # Define o nome da aplicação como 'vendedores'.
