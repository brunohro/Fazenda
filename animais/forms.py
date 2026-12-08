from django import forms
from django.contrib.auth.models import User
from .models import Animal

class AnimalForm(forms.ModelForm):
    class Meta:
        model = Animal
        fields = ['nome', 'idade', 'especie', 'raca', 'peso', 'data_nascimento']

    def save(self, commit=True):
        animal = super().save(commit=False)

        if commit:
            animal.save()
        return animal
    

