from django.shortcuts import render
from .models import Products
from rest_framework import viewsets
from .serializer import ProductsSerializer


class ProductsView(viewsets.ModelViewSet):
    queryset=Products.objects.all()
    serializer_class=ProductsSerializer

