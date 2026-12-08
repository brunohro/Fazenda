from django.urls import path
from .views import EquipamentoListView

urlpatterns = [
    path('equipamentos/', EquipamentoListView.as_view(), name='listar_equipamentos'),
]
