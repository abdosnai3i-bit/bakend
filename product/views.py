from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated , IsAuthenticatedOrReadOnly
from .models import Product
from .serializers import ProductSerializer
from rest_framework.viewsets import ModelViewSet
class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes =[IsAuthenticatedOrReadOnly]
"""
@api_view(['GET'])
def get_products(request):

    products = Product.objects.all()
    serializer = ProductSerializer(products,many=True, context={'request':request})
    return Response(serializer.data)
@api_view(['POST'])
def create_product(request):
     serializer = ProductSerializer(data=request.data)
     if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status=201)
     return Response(serializer.data,status=400)
@api_view(['PUT'])
def update_product(request,id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status=404)
    serializer = ProductSerializer(product,data=request.data)
    if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status=201)
    return Response(serializer.data,status=400)
         
      """
