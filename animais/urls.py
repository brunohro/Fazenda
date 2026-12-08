from django.urls import path
from .views import AnimalListView

urlpatterns = [
    path('animais/', AnimalListView.as_view(), name='listar_animais'),
]