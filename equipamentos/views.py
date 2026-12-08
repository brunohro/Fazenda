from django.shortcuts import render
from .models import Equipamento, Tipo, Local
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

class EquipamentoListView(LoginRequiredMixin, ListView):
    model = Equipamento
    template_name = 'equipamentos/listar_equipamentos.html'
    context_object_name = 'equipamentos'
    ordering = ['Tipo']  # Ordena os equipamentos pelo tipo

class CadastroEquipamentoView(LoginRequiredMixin, CreateView):
    model = Equipamento
    template_name = 'equipamentos/cadastro_equipamento.html'
    fields = ['Tipo', 'Local', 'data_compra', 'valor', 'imagem']
    success_url = reverse_lazy('listar_equipamentos')  # Redireciona para a página de listagem de equipamentos após o cadastro bem-sucedido

class EquipamentoUpdateView(LoginRequiredMixin, UpdateView):
    model = Equipamento
    template_name = 'equipamentos/cadastro_equipamento.html'
    fields = ['Tipo', 'Local', 'data_compra', 'valor', 'imagem']
    success_url = reverse_lazy('listar_equipamentos')  # Redireciona para a lista de equipamentos após a atualização bem-sucedida

class EquipamentoDeleteView(LoginRequiredMixin, DeleteView):
    model = Equipamento
    template_name = 'equipamentos/confirmar_exclusão.html'
    success_url = reverse_lazy('listar_equipamentos')  # Redireciona para a lista de equipamentos após a exclusão bem-sucedida