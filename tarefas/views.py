from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarefa

def login(request):
    return render(request, 'login.html')

def criartarefa(request):
    return render(request, 'tarefasdecasa/criar_tarefa.html')

def listatarefa(request):
    return render(request, 'tarefasdecasa/lista_tarefas.html')

def editartarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id)

    if request.method == 'POST':
        tarefa.titulo = request.POST.get('titulo')
        tarefa.descricao = request.POST.get('descricao')
        tarefa.save()
        return redirect('listatarefa')

    return render(request, 'tarefasdecasa/editar_tarefa.html', {'tarefa': tarefa})



