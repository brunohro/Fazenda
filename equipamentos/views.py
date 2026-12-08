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


