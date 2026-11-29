from sys import path

from django.contrib.admindocs import views
from django import views
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def drawing(request):
    return render(request, "drawing.html")