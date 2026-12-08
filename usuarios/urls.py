from django.urls import path
from .views import CadastroUsuarioView, LoginUsuarioView, LogoutUsuarioView

urlpatterns = [
    path('usuarios/cadastro/', CadastroUsuarioView.as_view(), name='cadastro'),
    path('usuarios/login/', LoginUsuarioView.as_view(), name='login'),
    path('usuarios/logout/', LogoutUsuarioView.as_view(), name='logout'),
]