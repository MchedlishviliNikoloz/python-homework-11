from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('increase-price/', views.increase_price, name='increase_price'),
    path('increase-quantity/', views.increase_quantity, name='increase_quantity'),
]