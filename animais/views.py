from django.shortcuts import render
from .models import Animal
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy

class AnimalListView(LoginRequiredMixin, ListView):
    model = Animal
    template_name = 'animais/listar_animais.html'
    context_object_name = 'animais'
    ordering = ['nome']  # Ordena os animais pelo nome


class CadastroAnimalView(LoginRequiredMixin, CreateView):
    model = Animal
    template_name = 'animais/cadastro_animal.html'
    fields = ['nome', 'idade', 'especie', 'raca', 'peso', 'data_nascimento']
    success_url = reverse_lazy('listar_animais')  # Redireciona para a página de listagem de animais após o cadastro bem-sucedido
