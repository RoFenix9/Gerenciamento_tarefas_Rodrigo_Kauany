from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarefa, Categoria
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User
from django.contrib.auth import logout as auth_logout

def login(request):
    if request.method == 'POST':
        usuario = request.POST.get('username')
        senha = request.POST.get('password')

        user = authenticate(request, username=usuario, password=senha)

        if user:
            auth_login(request, user)
            return redirect('listatarefa')

        return render(request, 'tarefasdecasa/login.html', {
            'erro': 'Usuário ou senha incorretos.'
        })

    return render(request, 'tarefasdecasa/login.html')


def cadastro(request):
    if request.method == 'POST':
        usuario = request.POST.get('username')
        email = request.POST.get('email')
        senha = request.POST.get('password')
        confirmar = request.POST.get('confirmar')

        if User.objects.filter(username=usuario).exists():
            return render(request, 'tarefasdecasa/cadastro.html', {
                'erro': 'Esse nome de usuário já está cadastrado. Esqueceu sua senha? Entre em contato com a nossa equipe para realizar a mudança de senha.'
            })

        if User.objects.filter(email=email).exists():
            return render(request, 'tarefasdecasa/cadastro.html', {
                'erro': 'Esse e-mail já está cadastrado. Esqueceu sua senha? Entre em contato com a nossa equipe para realizar a mudança de senha.'
            })

        if senha != confirmar:
            return render(request, 'tarefasdecasa/cadastro.html', {
                'erro': 'As senhas não são iguais.'
            })

        User.objects.create_user(
            username=usuario,
            email=email,
            password=senha
        )

        return redirect('login')

    return render(request, 'tarefasdecasa/cadastro.html')


def criartarefa(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descricao = request.POST.get('descricao')
        categoria_nome = request.POST.get('categoria')
        status = request.POST.get('status')

        categoria = None

        if categoria_nome:
            categoria, criada = Categoria.objects.get_or_create(nome=categoria_nome)

        Tarefa.objects.create(
            titulo=titulo,
            descricao=descricao,
            categoria=categoria,
            concluida=(status == 'concluida')
        )

        return redirect('listatarefa')

    return render(request, 'tarefasdecasa/criar_tarefa.html')


def listatarefa(request):
    tarefas = Tarefa.objects.all().order_by('-criada_em')

    total = tarefas.count()
    concluidas = tarefas.filter(concluida=True).count()
    pendentes = tarefas.filter(concluida=False).count()

    return render(request, 'tarefasdecasa/lista_tarefas.html', {
        'tarefas': tarefas,
        'total': total,
        'concluidas': concluidas,
        'pendentes': pendentes
    })

def editartarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id)
    categorias = Categoria.objects.all()

    if request.method == 'POST':
        tarefa.titulo = request.POST.get('titulo')
        tarefa.descricao = request.POST.get('descricao')

        categoria_nome = request.POST.get('categoria')

        if categoria_nome:
            categoria, criada = Categoria.objects.get_or_create(nome=categoria_nome)
            tarefa.categoria = categoria
        else:
            tarefa.categoria = None

        status = request.POST.get('status')
        tarefa.concluida = (status == 'concluida')

        tarefa.save()

        return redirect('listatarefa')

    return render(request, 'tarefasdecasa/editar_tarefa.html', {
        'tarefa': tarefa,
        'categorias': categorias
    })


def excluirtarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id)

    if request.method == 'POST':
        tarefa.delete()

    return redirect('listatarefa')

def perfil(request):
    if not request.user.is_authenticated:
        return redirect('login')

    return render(request, 'tarefasdecasa/perfil.html')


def sair(request):
    auth_logout(request)
    return redirect('login')

