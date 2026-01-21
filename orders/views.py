from django.shortcuts import render

# Create your views here.
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from products.models import Product
from .models import Order

@login_required
def place_order(request, product_id):
    product = Product.objects.get(id=product_id)
    Order.objects.create(user=request.user, product=product)
    return redirect('products')
