from multiprocessing import context

from django.http import HttpResponse
from django.http.response import HttpResponseNotFound
from django.shortcuts import render

products = {
        "Macbook Air 2025": {
            "price": 2000,
            "description": "This is macbook air 2025"
        },
        "iPhone 16 Pro": {
            "price": 1200,
            "description": "This is iphone 16 pro"
        },
        "Samsung Galaxy S25": {
            "price": 900,
            "description": "This is samsung galaxy s25"
        },
        "Sony WH-1000XM5": {
            "price": 350,
            "description": "This is sony wh-1000xm5"
        },
        "iPad Air 2025": {
            "price": 700,
            "description": "This is ipad air 2025"
        }
    }
def home(request):
    context = {
        "product": products
    }
    return render(request, 'index.html',context)

def about(request):
    return HttpResponse("An error happened while serving this page",status=500)

def product(request,name):

    product = products.get(name)
    if not product:
        return HttpResponseNotFound(f"There isn't {name} in products")

    context = {
        "product_info": product,
    }

    return render(request,'product.html',context)

def user(request,userid):
    return HttpResponse(f"This is user {userid}")