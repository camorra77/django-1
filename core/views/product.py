from django.shortcuts import render
from django.http import HttpResponseNotFound
from core.models import Product


def product(request,name):

    try:
        product = Product.objects.get(title=name)
    except Product.DoesNotExist:
        return HttpResponseNotFound("Proizvod is not found")

    return render(request,'product.html',context = {
        "product": product,
    })

