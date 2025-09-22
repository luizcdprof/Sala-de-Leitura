from django.shortcuts import get_object_or_404, render
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test

from .models import Livro
from .forms import LivroForm
from usuario.views import is_bibliotecario

# Create your views here.
def livro_listar(request):
    livros = Livro.objects.all().order_by('titulo')

    return render(request, 'livro_listar.html', {'livros': livros})

@login_required
@user_passes_test(is_bibliotecario)
def livro_cadastrar(request):
    if request.method == 'POST':
        form = LivroForm(request.POST, request.FILES)
        if form.is_valid():
            livro = form.save()
            messages.success(request, 'Livro cadastrado com sucesso!')
            return render(request, 'livro_exibir.html', {'livro': livro})
        else:
            messages.error(request, 'Erro ao cadastrar livro. Verifique os dados e tente novamente.')
    else:
        form = LivroForm()
    return render(request, 'livro_cadastrar.html', {'form': form})

@login_required
@user_passes_test(is_bibliotecario)
def livro_atualizar(request, id):
    livro = get_object_or_404(Livro, id=id)
    if request.method == 'POST':
        form = LivroForm(request.POST, request.FILES, instance=livro)
        if form.is_valid():
            livro = form.save()
            messages.success(request, 'Livro atualizado com sucesso!')
            return render(request, 'livro_exibir.html', {'livro': livro})
        else:
            messages.error(request, 'Erro ao atualizar livro. Verifique os dados e tente novamente.')
    else:
        form = LivroForm(instance=livro)
    return render(request, 'livro_cadastrar.html', {'form': form, 'editar': True})

@login_required
@user_passes_test(is_bibliotecario)
def livro_excluir(request, id):
    livro = get_object_or_404(Livro, id=id)
    if request.method == 'POST':
        livro.delete()
        messages.success(request, 'Livro excluído com sucesso!')
        return render(request, 'livro_listar.html')
    return render(request, 'livro_confirmar_exclusao.html', {'livro': livro})

@login_required
def livro_exibir(request, id=None):
    if id:
        livro = get_object_or_404(Livro, id=id)
    else:
        messages.error(request, 'ID do livro não fornecido.')
        return render(request, 'livro_listar.html')

    return render(request, 'livro_exibir.html', {'livro': livro})