from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer

from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    @action(detail=False, methods=['get'])
    def active_products(self, request):
        active_products = Product.objects.filter(is_active=True)
        serializer = self.get_serializer(active_products, many=True)
        return Response(serializer.data)
