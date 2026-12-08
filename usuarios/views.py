from django.shortcuts import render
from django.views.generic import CreateView
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy

from .forms import CadastroUsuarioForm

class CadastroUsuarioView(CreateView):
    form_class = CadastroUsuarioForm
    template_name = 'usuarios/cadastro.html'
    success_url = reverse_lazy('login')  # Redireciona para a página de login após o cadastro bem-sucedido


class LoginUsuarioView(LoginView):
    template_name = 'usuarios/login.html'
    sucess_url = reverse_lazy('listar_animais')  # Redireciona para a página de listagem de animais após o login bem-sucedido

class LogoutUsuarioView(LogoutView):
    next_page = reverse_lazy('login')  # Redireciona para a página de login após o logout