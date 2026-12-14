from django.shortcuts import get_object_or_404, redirect, render
from alunos.models import Aluno
from disciplinas.models import Disciplina
from .models import Matriculado


def cadastrar(request):
    if request.method == 'POST':
        aluno_id = request.POST['aluno_id']
        disciplina_id = request.POST['disciplina_id']
        numero = request.POST['numero']
        curso = request.POST['curso']
        situacao = request.POST['situacao']

        matricula = Matriculado(
            aluno_id=aluno_id,
            disciplina_id=disciplina_id,
            numero=numero,
            curso=curso,
            situacao=situacao,
        )
        matricula.save()
        return redirect('cadastrar_matricula')

    alunos = Aluno.objects.all()
    disciplinas = Disciplina.objects.all().order_by('nome')
    return render(request, 'matriculado/cadastrar.html', {'alunos': alunos, 'disciplinas': disciplinas})

def listar(request):
    matriculas = Matriculado.objects.all().order_by('numero')
    return render(request, 'matriculado/listar.html', {'matriculas': matriculas})


def pesquisar(request):
    termo = request.GET.get('numero', '').strip()
    matriculas = Matriculado.objects.none()
    if termo:
        matriculas = Matriculado.objects.filter(numero__icontains=termo)
    return render(request, 'matriculado/pesquisar.html', {'matriculas': matriculas, 'termo': termo})

def editar(request, matricula_id):
    matricula = get_object_or_404(Matriculado, id=matricula_id)
    if request.method == 'POST':
        matricula.aluno_id = request.POST['aluno_id']
        matricula.disciplina_id = request.POST['disciplina_id']
        matricula.numero = request.POST['numero']
        matricula.curso = request.POST['curso']
        matricula.situacao = request.POST['situacao']
        matricula.save()
        return redirect('listar_matricula')
    return render(request, 'matriculado/editar.html', {
        'matricula': matricula,
        'alunos': Aluno.objects.all(),
        'disciplinas': Disciplina.objects.all().order_by('nome'),
    })

def excluir(request, matricula_id):
    matricula = get_object_or_404(Matriculado, id=matricula_id)
    if request.method == 'POST':
        matricula.delete()
        return redirect('listar_matricula')
    return render(request, 'matriculado/excluir.html', {'matricula': matricula})