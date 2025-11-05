from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
 
# Create your views here.
def ingreso_muestras(request):
    return HttpResponse("ingreso_muestras.html")