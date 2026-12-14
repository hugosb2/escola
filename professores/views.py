from django.shortcuts import get_object_or_404, redirect, render
from .models import Professor


def cadastrar(request):
    cadastrado = False
    if request.method == 'POST':
        nome = request.POST['nome']
        siape = request.POST['siape']
        email = request.POST['email']
        telefone = request.POST['telefone']
        formacao = request.POST['formacao']
        disciplina = request.POST['disciplina']
        professor = Professor(
            nome=nome,
            siape=siape,
            email=email,
            telefone=telefone,
            formacao=formacao,
            disciplina=disciplina,
        )
        professor.save()
        cadastrado = True
    return render(request, 'professores/cadastrar.html', {'cadastrado': cadastrado})


def listar(request):
    professores = Professor.objects.all().order_by('nome')
    return render(request, 'professores/listar.html', {'professores': professores})


def pesquisar(request):
    nome = request.GET.get('nome', '').strip()
    professores = Professor.objects.none()
    if nome:
        professores = Professor.objects.filter(nome__icontains=nome)
    return render(request, 'professores/pesquisar.html', {'professores': professores, 'nome': nome})

def editar(request, siape):
    professor = get_object_or_404(Professor, siape=siape)
    if request.method == 'POST':
        professor.nome = request.POST['nome']
        professor.email = request.POST['email']
        professor.telefone = request.POST['telefone']
        professor.formacao = request.POST['formacao']
        professor.disciplina = request.POST['disciplina']
        professor.save()
        return redirect('listar_professores')
    return render(request, 'professores/editar.html', {'professor': professor})

def excluir(request, siape):
    professor = get_object_or_404(Professor, siape=siape)
    if request.method == 'POST':
        professor.delete()
        return redirect('listar_professores')
    return render(request, 'professores/excluir.html', {'professor': professor})