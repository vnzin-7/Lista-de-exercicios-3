# config/urls.py

from django.contrib import admin
from django.urls import path, include  # 1. IMPORTAR O 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    # 2. CONECTAR O NOVO APP 'calculadora'
    path('', include('core.urls')), 
]