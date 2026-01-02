from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import *
# Create your views here.

# @login_required(login_url='login')
def product_list(request):
    products = Product.objects.filter(is_available=True)
    return render(request, 'products/product_list.html', {'products': products})


def special_cakes(request):
    return render(request, 'products/specialcakes.html')
