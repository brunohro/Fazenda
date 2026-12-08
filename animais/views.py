from django.shortcuts import render
from .models import Animal
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from .forms import AnimalForm

#lista animais
class AnimalListView(LoginRequiredMixin, ListView):
    model = Animal
    template_name = 'animais/listar_animais.html'
    context_object_name = 'animais'
    ordering = ['nome']  # Ordena os animais pelo nome

#cadastro de animais
class CadastroAnimalView(LoginRequiredMixin, CreateView):
    model = Animal
    template_name = 'animais/cadastro_animal.html'
    fields = ['nome', 'idade', 'especie', 'raca', 'peso', 'data_nascimento']
    success_url = reverse_lazy('listar_animais')  # Redireciona para a página de listagem de animais após o cadastro bem-sucedido

#edição de animais 
class AnimalUpdateView(LoginRequiredMixin, UpdateView):
    model = Animal
    form_class = AnimalForm
    success_url = reverse_lazy('listar_animais')  # Redireciona para a lista de animais após a atualização bem-sucedida
    template_name = 'animais/cadastro_animal.html'
    context_object_name = 'animal'
    pk_url_kwarg = 'id'
    sucess_url = reverse_lazy('listar_animais')


class AnimalDeleteView(LoginRequiredMixin, DeleteView):
    model = Animal
    template_name = 'animais/remover_confirmar.html'
    context_object_name = 'animal'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('listar_animais')

