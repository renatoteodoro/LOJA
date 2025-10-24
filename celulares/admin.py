from django.contrib import admin  # Importa o módulo admin do Django para configurar a interface administrativa.

# Register your models here.  # Registre seus modelos aqui.
from .models import Celulares  # Importa o modelo Celulares do módulo atual.

@admin.register(Celulares)  # Registra o modelo Celulares no admin do Django.
class celularesAdmin(admin.ModelAdmin):  # Define a classe de administração para o modelo Celulares.
    list_display = ('marca', 'nome', 'preco', 'data_criacao')  # Campos exibidos na lista de objetos no admin.
    search_fields = ('marca', 'nome')  # Campos pelos quais é possível pesquisar no admin.
