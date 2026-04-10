from django.shortcuts import render, redirect, get_object_or_404
from .models import Livro

def lista_livros(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        autor = request.POST.get("autor")
        Livro.objects.create(titulo=titulo, autor=autor)
        return redirect("lista_livros")

    livros = Livro.objects.all()
    return render(request, "lista.html", {"livros": livros})

def marcar_lido(request, id):
    livro = get_object_or_404(Livro, id=id)
    livro.lido = True
    livro.save()
    return redirect("lista_livros")

def deletar_livro(request, id):
    livro = get_object_or_404(Livro, id=id)
    livro.delete()
    return redirect("lista_livros")
