from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login, name='login'),
    path('criartarefa/', views.criartarefa, name='criartarefa'),
    path('listatarefa/', views.listatarefa, name='listatarefa'),
    path('editartarefa/<int:id>/', views.editartarefa, name='editartarefa'),
    path('login/', views.login, name='login'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('excluir/<int:id>/', views.excluirtarefa, name='excluirtarefa'),
    path('perfil/', views.perfil, name='perfil'),
    path('sair/', views.sair, name='sair'),
]