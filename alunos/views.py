from django.shortcuts import get_object_or_404, redirect, render
from .models import Aluno


def cadastrar(request):
    if request.method == "POST":
        Aluno.objects.create(
            nome=request.POST.get("nome"),
            idade=request.POST.get("idade"),
            email=request.POST.get("email"),
            telefone=request.POST.get("telefone"),
            endereco=request.POST.get("endereco"),
            matricula=request.POST.get("matricula", ""),
            cpf=request.POST.get("cpf", ""),
            cnh=request.POST.get("cnh", ""),
        )
        return redirect("listar_alunos")

    return render(request, "alunos/cadastrar.html")


def listar(request):
    alunos = Aluno.objects.all()
    return render(request, "alunos/listar.html", {"alunos": alunos})


def pesquisar(request):
    termo = request.GET.get("q", "").strip()
    if termo:
        alunos = Aluno.objects.filter(nome__icontains=termo)
    else:
        alunos = Aluno.objects.all()

    return render(
        request,
        "alunos/pesquisar.html",
        {"alunos": alunos, "termo": termo},
    )


def atualizar(request, id):
    aluno = get_object_or_404(Aluno, id=id)

    if request.method == "POST":
        aluno.nome = request.POST.get("nome")
        aluno.idade = request.POST.get("idade")
        aluno.email = request.POST.get("email")
        aluno.telefone = request.POST.get("telefone")
        aluno.endereco = request.POST.get("endereco")
        aluno.matricula = request.POST.get("matricula", "")
        aluno.cpf = request.POST.get("cpf", "")
        aluno.cnh = request.POST.get("cnh", "")
        aluno.save()
        return redirect("pesquisar_alunos")

    return render(request, "alunos/atualizar.html", {"aluno": aluno})


def deletar(request, id):
    aluno = get_object_or_404(Aluno, id=id)

    if request.method == "POST":
        aluno.delete()
        return redirect("pesquisar_alunos")

    return render(request, "alunos/deletar.html", {"aluno": aluno})