from django.shortcuts import render
from .models import Animal
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

class AnimalListView(LoginRequiredMixin, ListView):
    model = Animal
    template_name = 'animais/listar_animais.html'
    context_object_name = 'animais'
    ordering = ['nome']  # Ordena os animais pelo nome
