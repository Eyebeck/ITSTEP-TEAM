from django.shortcuts import render
from django.http import HttpResponse
from .models import product

def test_view(request):
    return HttpResponse("Welcome to the Home Page!")

def about(request):
    return HttpResponse("this one is about the page")

def index(request):
    return render(request, 'index.html', {"products": product})

def style(request):
    return render(request, 'style.css')