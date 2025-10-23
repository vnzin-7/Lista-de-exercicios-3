# config/core/views.py

from django.http import HttpResponse

def soma(request, num1, num2):
    # A lógica da soma
    resultado = num1 + num2
    return HttpResponse(f"<h1>Resultado: {resultado}</h1>")