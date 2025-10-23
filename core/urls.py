# config/core/urls.py

from django.urls import path
from . import views  # Garanta que está importando views corretamente

urlpatterns = [
    # Verifique se o nome aqui corresponde exatamente ao da função:
    path('soma/<int:num1>/<int:num2>/', views.soma, name='soma'),
]