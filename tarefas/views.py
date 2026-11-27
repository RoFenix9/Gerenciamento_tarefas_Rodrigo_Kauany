from django.shortcuts import render

def login(request):
    return render(request, 'login.html')

def criartarefa(request):
    return render(request, 'tarefasdecasa/criar_tarefa.html')

def listatarefa(request):
    return render(request, 'tarefasdecasa/lista_tarefas.html')




