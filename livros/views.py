from django.shortcuts import get_object_or_404, redirect, render
from .models import Livro


def cadastrar(request):
    cadastrado = False
    if request.method == 'POST':
        codigo = request.POST['codigo']
        titulo = request.POST['titulo']
        autor = request.POST['autor']
        ano = request.POST['ano']
        livro = Livro(codigo=codigo,
titulo=titulo,
            autor=autor,
            ano=ano,
        )
        livro.save()
        cadastrado = True
    return render(request, 'livros/cadastrar.html', {'cadastrado': cadastrado})


def listar(request):
    livros = Livro.objects.all().order_by('titulo')
    return render(request, 'livros/listar.html', {'livros': livros})


def pesquisar(request):
    termo = request.GET.get('titulo', '').strip()
    livros = Livro.objects.none()
    if termo:
        livros = Livro.objects.filter(titulo__icontains=termo)
    return render(request, 'livros/pesquisar.html', {'livros': livros, 'termo': termo})

def editar(request, codigo):
    livro = get_object_or_404(Livro, codigo=codigo)
    if request.method == 'POST':
        livro.titulo = request.POST['titulo']
        livro.autor = request.POST['autor']
        livro.ano = request.POST['ano']
        livro.save()
        return redirect('listar_livros')
    return render(request, 'livros/editar.html', {'livro': livro})

def excluir(request, codigo):
    livro = get_object_or_404(Livro, codigo=codigo)
    if request.method == 'POST':
        livro.delete()
        return redirect('listar_livros')
    return render(request, 'livros/excluir.html', {'livro': livro})
