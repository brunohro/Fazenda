from django import forms
from .models import Equipamento, Tipo, Local

class Tipoform(forms.ModelForm):
    class Meta:
        model = Tipo
        fields = ['nome']

class Localform(forms.ModelForm):
    class Meta:
        model = Local
        fields = ['nome']

class EquipamentoForm(forms.ModelForm):
    class Meta:
        model = Equipamento
        fields = ['Tipo', 'Local', 'data_compra', 'valor', 'imagem']

        