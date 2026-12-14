from django.shortcuts import get_object_or_404, redirect, render

from .models import Disciplina


def cadastrar(request):
    if request.method == 'POST':
        codigo = request.POST['codigo']
        nome = request.POST['nome']
        Disciplina.objects.create(codigo=codigo, nome=nome)
    return render(request, 'disciplinas/cadastrar.html')


def listar(request):
    disciplinas = Disciplina.objects.all().order_by('nome')
    return render(request, 'disciplinas/listar.html', {'disciplinas': disciplinas})


def pesquisar(request):
    nome = request.GET.get('nome', '').strip()
    disciplinas = Disciplina.objects.none()
    if nome:
        disciplinas = Disciplina.objects.filter(nome__icontains=nome)
    return render(request, 'disciplinas/pesquisar.html', {'disciplinas': disciplinas, 'nome': nome})

def editar(request, codigo):
    disciplina = get_object_or_404(Disciplina, codigo=codigo)
    if request.method == 'POST':
        disciplina.nome = request.POST['nome']
        disciplina.save()
        return render(request, 'disciplinas/editar.html', {'disciplina': disciplina, 'mensagem': 'Disciplina atualizada com sucesso!'})
    return render(request, 'disciplinas/editar.html', {'disciplina': disciplina})

def excluir(request, codigo):
    disciplina = get_object_or_404(Disciplina, codigo=codigo)
    if request.method == 'POST':
        disciplina.delete()
        return redirect('listar_disciplinas')
    return render(request, 'disciplinas/excluir.html', {'disciplina': disciplina})
