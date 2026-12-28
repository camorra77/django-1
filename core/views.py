from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def about(request):
    return HttpResponse("An error happened while serving this page",status=500)

def product(request,name):
    return HttpResponse(f"This is {name}")

def user(request,userid):
    return HttpResponse(f"This is user {userid}")