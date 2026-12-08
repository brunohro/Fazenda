from django.urls import path
from .views import EquipamentoListView, CadastroEquipamentoView, EquipamentoUpdateView, EquipamentoDeleteView

urlpatterns = [
    path('equipamentos/', EquipamentoListView.as_view(), name='listar_equipamentos'),
    path('equipamentos/cadastro/', CadastroEquipamentoView.as_view(), name='cadastro_equipamento'),
    path('equipamentos/editar/<int:pk>/', EquipamentoUpdateView.as_view(), name='editar_equipamento'),
    path('equipamentos/remover/<int:pk>/', EquipamentoDeleteView.as_view(), name='remover_equipamento')
]
