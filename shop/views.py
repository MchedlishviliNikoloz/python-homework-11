from django.shortcuts import render, redirect
from django.db.models import Q, F
from .models import Product

# Create your views here.

def home(request):
    all_products = Product.objects.all()

    # Q expressions
    price_or_quantity = Product.objects.filter(Q(price__gt=50) | Q(quantity__lt=10))
    phone_and_range = Product.objects.filter(Q(name__icontains="phone") & Q(price__range=(100, 500)))
    not_price_lt_200 = Product.objects.filter(~Q(price__lt=200))

    # F expressions
    price_gt_quantity = Product.objects.filter(price__gt=F('quantity'))

    context = {
        'all_products': all_products,
        'price_or_quantity': price_or_quantity,
        'phone_and_range': phone_and_range,
        'not_price_lt_200': not_price_lt_200,
        'price_gt_quantity': price_gt_quantity,
    }

    return render(request, 'home.html', context)

def increase_price(request):
    Product.objects.update(price=F('price') + 10)

    return redirect('home')

def increase_quantity(request):
    Product.objects.update(quantity=F('quantity') + 1)

    return redirect('home')