from django.urls import path
from .views import AnimalListView, CadastroAnimalView

urlpatterns = [
    path('', AnimalListView.as_view(), name='listar_animais'),
    path('cadastro/', CadastroAnimalView.as_view(), name='cadastro_animal'),
]