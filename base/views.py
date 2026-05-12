from django.shortcuts import render
from .models import Product 
from django.http import HttpResponse

# Create your views here.

def homepage (request):
    product = Product.objects.all()
    
    q = request.GET.get ('q') if request.GET.get('q') != None else ''

    if q:
        product = Product.objects.filter(product_name_icontains=q)
    else:
        product = Product.objects.all()
    
    context = {
        "product":product
    }

    return render (request, "index.html", context)

def detail_page (request, pk):
    try:
        product = Product.objects.get(id=pk)
    except Product.DoesNotExist:
        return HttpResponse ("Product Not Found")
    
    context = {
        "product":product,
    }

    return render (request, "detail.html", context)