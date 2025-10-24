README - Projeto Django Celulares e Vendedores

Este documento explica passo a passo como configurar e executar o projeto em uma nova máquina.

Pré-requisitos:
- Python 3.8 ou superior instalado
- Git instalado
- Acesso à internet para clonar o repositório e instalar dependências

Passo 1: Clonar o projeto do GitHub
Abra o terminal ou prompt de comando e execute o seguinte comando para clonar o repositório:
git clone <URL_DO_REPOSITORIO>

Substitua <URL_DO_REPOSITORIO> pela URL real do repositório no GitHub.

Passo 2: Navegar para o diretório do projeto
Após o clone, navegue para o diretório do projeto:
cd <NOME_DO_DIRETORIO>

Onde <NOME_DO_DIRETORIO> é o nome da pasta criada pelo clone (geralmente o nome do repositório).

Passo 3: Criar um ambiente virtual (venv)
Crie um ambiente virtual para isolar as dependências do projeto:
python -m venv venv

Ative o ambiente virtual:
- No Windows: venv\Scripts\activate
- No Linux/Mac: source venv/bin/activate

Passo 4: Instalar as dependências
Com o ambiente virtual ativado, instale as dependências listadas no arquivo requirements.txt:
pip install -r requirements.txt

Passo 5: Configurar o banco de dados
Execute as migrações para criar as tabelas no banco de dados:
python manage.py migrate

Passo 6: Criar um superusuário (opcional, para acessar o admin)
Para acessar a interface administrativa do Django, crie um superusuário:
python manage.py createsuperuser

Siga as instruções para definir nome de usuário, email e senha.

Passo 7: Executar o servidor de desenvolvimento
Inicie o servidor de desenvolvimento:
python manage.py runserver

O projeto estará disponível em http://127.0.0.1:8000/

Passo 8: Acessar o projeto
- Página inicial: http://127.0.0.1:8000/
- Painel administrativo: http://127.0.0.1:8000/admin/ (use as credenciais do superusuário criado)

Estrutura do projeto:
- app/: Configurações principais do Django
- celulares/: Aplicação para gerenciamento de celulares
- vendedores/: Aplicação para gerenciamento de vendedores
- static/: Arquivos estáticos (CSS, JS, imagens)
- media/: Arquivos de mídia enviados pelos usuários
- templates/: Templates HTML

Funcionalidades:
- Listar, cadastrar, editar e excluir celulares
- Interface administrativa para gerenciamento
- Upload de imagens para celulares
- Sistema de mensagens para feedback ao usuário

Notas:
- Certifique-se de que todas as migrações foram aplicadas antes de executar o servidor.
- Em produção, configure as variáveis de ambiente adequadamente (DEBUG=False, SECRET_KEY segura, etc.).
- Para servir arquivos de mídia em produção, configure um servidor web como Nginx ou Apache.