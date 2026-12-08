from django.urls import path
from .views import AnimalListView

urlpatterns = [
    path('', AnimalListView.as_view(), name='listar_animais'),
]