from django.shortcuts import render  # Importa a função render para renderizar templates.
from .models import Celulares  # Importa o modelo Celulares do aplicativo atual.
from django.shortcuts import get_object_or_404  # Importa a função get_object_or_404 para obter objetos ou retornar 404.
from .forms import CelularesForm  # Importa o formulário CelularesForm do aplicativo atual.
from django.contrib import messages  # Importa o módulo messages para exibir mensagens ao usuário.
from django.shortcuts import redirect  # Importa a função redirect para redirecionar após ações.

# Create your views here.  # Crie suas views aqui.

def celulares_view(request):  # Define a view para listar celulares.  # Listar Celulares
	celulares = Celulares.objects.all()  # Obtém todos os objetos Celulares do banco de dados.
	return render(request, 'listar.html', {'celulares': celulares})  # Renderiza o template 'listar.html' com a lista de celulares.

def detalhe_view(request, pk):  # Define a view para exibir detalhes de um celular específico.  # Detalhe do Celular
    s = get_object_or_404(Celulares, pk=pk)  # Obtém o objeto Celulares com a chave primária pk, ou retorna 404 se não encontrado.
    return render(request, 'detalhe.html', {'s': s})  # Renderiza o template 'detalhe.html' com o objeto celular.

def cadastrar_view(request):  # Define a view para cadastrar um novo celular.  # Cadastrar Celulares
    if request.method == 'POST':  # Verifica se a requisição é POST (envio de formulário).
        form = CelularesForm(request.POST, request.FILES)  # Cria uma instância do formulário com dados POST e arquivos.
        if form.is_valid():  # Verifica se o formulário é válido.
            form.save()  # Salva o novo celular no banco de dados.
            messages.success(request, 'Celular cadastrado com sucesso.')  # Exibe mensagem de sucesso.
            return redirect('listar')  # Redireciona para a view 'listar'.
    else:  # Se a requisição não é POST, cria um formulário vazio.
        form = CelularesForm()
    return render(request, 'form.html', {'form': form, 'titulo': 'Cadastrar Celulares'})  # Renderiza o template 'form.html' com o formulário.

def editar_view(request, pk):  # Define a view para editar um celular existente.  # Editar Celulares
    s = get_object_or_404(Celulares, pk=pk)  # Obtém o objeto Celulares a ser editado.
    if request.method == 'POST':  # Verifica se a requisição é POST.
        form = CelularesForm(request.POST, request.FILES, instance=s)  # Cria formulário com dados POST, arquivos e instância existente.
        if form.is_valid():  # Verifica se o formulário é válido.
            form.save()  # Salva as alterações no banco de dados.
            messages.success(request, 'Celular atualizado com sucesso.')  # Exibe mensagem de sucesso.
            return redirect('listar')  # Redireciona para 'listar'.
    else:  # Se não é POST, cria formulário preenchido com dados existentes.
        form = CelularesForm(instance=s)
    return render(request, 'form.html', {'form': form, 'titulo': 'Editar Celulares'})  # Renderiza o template 'form.html'.

def excluir_view(request, pk):  # Define a view para excluir um celular.  # Excluir Celulares
    s = get_object_or_404(Celulares, pk=pk)  # Obtém o objeto a ser excluído.
    if request.method == 'POST':  # Verifica se é POST (confirmação de exclusão).
        s.delete()  # Exclui o objeto do banco de dados.
        messages.success(request, 'Celular excluído.')  # Exibe mensagem de sucesso.
        return redirect('listar')  # Redireciona para 'listar'.
    return render(request, 'confirmar_exclusao.html', {'s': s})  # Renderiza template de confirmação de exclusão.

def home_view(request):  # Define a view para a página inicial.  # Home Celulares
	
	return render(request, 'home.html')  # Renderiza o template 'home.html'.