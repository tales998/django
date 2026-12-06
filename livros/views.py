from django.shortcuts import get_object_or_404, redirect, render
from .models import Livro

def cadastrar_livros(request):
        if request.method == "POST":
            Livro.objects.create(
            nome = request.POST.get("nome"),
            autor = request.POST.get("autor"),
            genero = request.POST.get("genero"),
            ano = request.POST.get("ano"),
            editora = request.POST.get("editora"),
            isbn = request.POST.get("isbn"),
            )
            return redirect("listar_livros")
            
        return render(request, "livros/cadastrar_livros.html")

def listar(request):
    livros = Livro.objects.all()
    return render(request, "livros/listar_livros.html", {"livros": livros})

def pesquisar(request):
    termo = request.GET.get("q", "").strip()
    if termo:
        livros = Livro.objects.filter(nome__icontains=termo)
    else:
        livros = Livro.objects.all()

    return render(
        request,
        "livros/pesquisar_livros.html",
        {"livros": livros, "termo": termo},
    )


def atualizar(request, id):
    livro = get_object_or_404(Livro, id=id)

    if request.method == "POST":
        livro.nome = request.POST.get("nome")
        livro.autor = request.POST.get("autor")
        livro.genero = request.POST.get("genero")
        livro.ano = request.POST.get("ano")
        livro.editora = request.POST.get("editora")
        livro.isbn = request.POST.get("isbn")
        livro.save()
        return redirect("pesquisar_livros")

    return render(request, "livros/atualizar_livros.html", {"livro": livro})


def deletar(request, id):
    livro = get_object_or_404(Livro, id=id)

    if request.method == "POST":
        livro.delete()
        return redirect("pesquisar_livros")

    return render(request, "livros/deletar_livros.html", {"livro": livro})
