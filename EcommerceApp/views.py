from django.shortcuts import render
from django.http import HttpResponse
from .models import Shot

def shot_list(request):
    data = Shot.objects.all()
    return render(request, "shot_list.html", {"shots": data})

