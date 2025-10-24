from django import forms  # Importa o módulo forms do Django para criar formulários.
from .models import Celulares  # Importa o modelo Celulares do módulo atual.

class CelularesForm(forms.ModelForm):  # Define um formulário baseado no modelo Celulares.
    class Meta:  # Classe interna Meta para configurar o formulário.
        model = Celulares  # Especifica o modelo associado ao formulário.
        fields = ['nome', 'marca', 'preco', 'descricao', 'foto']  # Campos do modelo a serem incluídos no formulário.