from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login, name='login'),
    path('criartarefa/', views.criartarefa, name='criartarefa'),
    path('listatarefa/', views.listatarefa, name='listatarefa'),
    path('editartarefa/<int:id>/', views.editartarefa, name='editartarefa'),
    path('login/', views.login, name='login'),
    path('cadastro/', views.cadastro, name='cadastro'),
]