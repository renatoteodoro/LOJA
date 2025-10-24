from django.db import models  # Importa o módulo models do Django para definir modelos de banco de dados.

# Create your models here.  # Crie seus modelos aqui.
# Modelagem da tabela Celulares  # Define o modelo para a tabela Celulares no banco de dados.
class Celulares(models.Model):  # Define a classe do modelo Celulares, herdando de models.Model.  # ID do celular (campo implícito 'id' como chave primária).
    nome = models.CharField(max_length=100)  # Campo para o nome do celular, string com no máximo 100 caracteres.  # Nome do celular
    marca = models.CharField(max_length=50)  # Campo para a marca do celular, string com no máximo 50 caracteres.  # Marca do celular
    preco = models.DecimalField(max_digits=10, decimal_places=2)  # Campo para o preço, decimal com até 10 dígitos e 2 casas decimais.  # Preço do celular
    descricao = models.TextField(blank=True, null=True)  # Campo para descrição, texto longo, opcional (pode ser vazio ou nulo).
    foto = models.ImageField(upload_to='media/', blank=True, null=True)  # Campo para foto, imagem enviada para 'media/', opcional.
    data_criacao = models.DateTimeField(auto_now_add=True)  # Campo para data de criação, preenchido automaticamente na criação.

    class Meta:  # Classe interna Meta para configurações adicionais do modelo.
        ordering = ['data_criacao']  # Ordena os objetos por data de criação ascendente.

    def __str__(self):  # Método para representação em string do objeto.
        return f"{self.marca} {self.nome}"  # Retorna uma string formatada com marca e nome.