from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('tarefas.urls')),
    path('', lambda request: redirect('listatarefa')),
    # path('usuarios/', include('usuarios.urls')),
]