from django.shortcuts import get_object_or_404, redirect, render
from .models import Aluno


# Create your views here.
def cadastrar(request):
    if request.method == 'POST':
        nome = request.POST['nome']
        matricula = request.POST['matricula']
        idade = request.POST['idade']
        email = request.POST['email']
        telefone = request.POST['telefone']
        endereco = request.POST['endereco']
        aluno = Aluno(nome=nome,matricula=matricula,idade=idade,email=email,telefone=telefone,endereco=endereco)
        aluno.save()

    return render(request, 'alunos/cadastrar.html')

def pesquisar(request):
    nome = request.GET.get('nome', '').strip()
    alunos = Aluno.objects.none()
    if nome:
        alunos = Aluno.objects.filter(nome__icontains=nome)
    return render(request, 'alunos/pesquisar.html', {'alunos': alunos, 'nome': nome})

def listar(request):
    alunos = Aluno.objects.all().order_by('nome')
    return render(request, 'alunos/listar.html', {'alunos': alunos})

def editar(request, matricula):
    aluno = get_object_or_404(Aluno, matricula=matricula)
    if request.method == 'POST':
        aluno.nome = request.POST['nome']
        aluno.matricula = request.POST['matricula']
        aluno.idade = request.POST['idade']
        aluno.email = request.POST['email']
        aluno.telefone = request.POST['telefone']
        aluno.endereco = request.POST['endereco']
        aluno.save()
        return render(request, 'alunos/editar.html', {'aluno': aluno, 'mensagem': 'Aluno atualizado com sucesso!'})
    return render(request, 'alunos/editar.html', {'aluno': aluno})

def excluir(request, matricula):
    aluno = get_object_or_404(Aluno, matricula=matricula)
    if request.method == 'POST':
        aluno.delete()
        return redirect('listar_alunos')
    return render(request, 'alunos/excluir.html', {'aluno': aluno})

