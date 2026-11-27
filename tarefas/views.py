from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarefa
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User

def login(request):
    if request.method == 'POST':
        usuario = request.POST.get('username')
        senha = request.POST.get('password')

        user = authenticate(request, username=usuario, password=senha)

        if user:
            auth_login(request, user)
            return redirect('listatarefa')

        return render(request, 'login.html', {'erro': 'Usuário ou senha incorretos.'})

    return render(request, 'tarefasdecasa/login.html')

def cadastro(request):
    if request.method == 'POST':
        usuario = request.POST.get('username')
        email = request.POST.get('email')
        senha = request.POST.get('password')
        confirmar = request.POST.get('confirmar')

        if senha == confirmar:
            User.objects.create_user(username=usuario, email=email, password=senha)
            return redirect('login')

        return render(request, 'tarefasdecasa/cadastro.html', {'erro': 'As senhas não são iguais.'})

    return render(request, 'tarefasdecasa/cadastro.html')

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



