from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def signal(request):
    return HttpResponse("Space blog is active")
def home(request):
    return render(request, 'home.html')
def planets(request):
    return render(request, 'planets.html')
def missions(request):
    return render(request, 'missions.html')
