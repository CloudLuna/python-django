from django.shortcuts import render
from django.http import HttpResponse
from .models import Product

#we call index to the principal page
#map  /products -> index
def index(request):
    products = Product.objects.all()
    return render(request,'index.html',
                  {'products':products})



# products/new
def newProducts(request):
    return HttpResponse("New products")