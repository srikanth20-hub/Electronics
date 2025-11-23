from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    x = 1
    y = 2
    return render(request, 'home.html')

def about(request):
    return HttpResponse("This is about page")