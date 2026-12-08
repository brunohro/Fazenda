from django.urls import path
from .views import AnimalListView, CadastroAnimalView, AnimalUpdateView, AnimalDeleteView

urlpatterns = [
    path('', AnimalListView.as_view(), name='listar_animais'),
    path('cadastro/', CadastroAnimalView.as_view(), name='cadastro_animal'),
    path('editar/<int:id>/', AnimalUpdateView.as_view(), name='editar_animal'),
    path('remover/<int:id>/', AnimalDeleteView.as_view(), name='remover_animal'),
]