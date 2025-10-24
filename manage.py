#!/usr/bin/env python  # Shebang para executar o script com Python.
"""Django's command-line utility for administrative tasks."""  # Utilitário de linha de comando do Django para tarefas administrativas.
import os  # Importa o módulo os para manipulação de variáveis de ambiente.
import sys  # Importa o módulo sys para acesso a argumentos da linha de comando.


def main():  # Define a função principal para executar tarefas administrativas.
    """Run administrative tasks."""  # Executa tarefas administrativas.
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')  # Define a variável de ambiente DJANGO_SETTINGS_MODULE para 'app.settings' se não estiver definida.
    try:  # Tenta importar o Django.
        from django.core.management import execute_from_command_line  # Importa a função execute_from_command_line do Django.
    except ImportError as exc:  # Se houver erro de importação,
        raise ImportError(  # Levanta um erro de importação com mensagem explicativa.
            "Couldn't import Django. Are you sure it's installed and "  # Não foi possível importar o Django. Você tem certeza de que está instalado e
            "available on your PYTHONPATH environment variable? Did you "  # disponível na variável de ambiente PYTHONPATH? Você
            "forget to activate a virtual environment?"  # esqueceu de ativar um ambiente virtual?
        ) from exc  # Preserva a exceção original.
    execute_from_command_line(sys.argv)  # Executa o comando da linha de comando com os argumentos fornecidos.


if __name__ == '__main__':  # Se o script for executado diretamente,
    main()  # Chama a função main.
