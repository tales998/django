from django.shortcuts import get_object_or_404, redirect, render
from .models import Professor


def cadastrar(request):
    if request.method == "POST":
        Professor.objects.create(
            nome=request.POST.get("nome"),
            email=request.POST.get("email"),
            telefone=request.POST.get("telefone"),
            endereco=request.POST.get("endereco"),
            matricula=request.POST.get("matricula", ""),
            cpf=request.POST.get("cpf", ""),
        )
        return redirect("listar_professores")

    return render(request, "professor/cadastrar.html")


def listar(request):
    professores = Professor.objects.all()
    return render(request, "professor/listar.html", {"professores": professores})


def pesquisar(request):
    termo = request.GET.get("q", "").strip()
    if termo:
        professores = Professor.objects.filter(nome__icontains=termo)
    else:
        professores = Professor.objects.all()

    return render(
        request,
        "professor/pesquisar.html",
        {"professores": professores, "termo": termo},
    )


def atualizar(request, id):
    professor = get_object_or_404(Professor, id=id)

    if request.method == "POST":
        professor.nome = request.POST.get("nome")
        professor.email = request.POST.get("email")
        professor.telefone = request.POST.get("telefone")
        professor.endereco = request.POST.get("endereco")
        professor.matricula = request.POST.get("matricula", "")
        professor.cpf = request.POST.get("cpf", "")
        professor.save()
        return redirect("pesquisar_professores")

    return render(request, "professor/atualizar.html", {"professor": professor})


def deletar(request, id):
    professor = get_object_or_404(Professor, id=id)

    if request.method == "POST":
        professor.delete()
        return redirect("pesquisar_professores")

    return render(request, "professor/deletar.html", {"professor": professor})