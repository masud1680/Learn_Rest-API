from django.shortcuts import get_object_or_404
from product.models import ProductModel, CategoryModel
from product.serializers import ProductSerializers, CategorySerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

# Create your views here.

@api_view(['GET', 'POST'])
def view_products(request):
    if request.method == 'POST':
        serializer = ProductSerializers(data = request.data, )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        
    if request.method == 'GET':
        products = ProductModel.objects.all()
        serializer = ProductSerializers(products, many=True, context={'request' : request})
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response( status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def view_spacific_products(request, pk):
    products = get_object_or_404(ProductModel, pk = pk)

    if request.method == 'GET':        
        serializer = ProductSerializers(products, context= {'request' : request})
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == 'PUT':
        serializer = ProductSerializers(products, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_426_UPGRADE_REQUIRED)
    if request.method == 'DELETE':
        products.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    return Response(serializer.error_messages, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'POST'])
def view_category(request):
    if request.method == 'GET':
        categorys = CategoryModel.objects.all()
        serializers = CategorySerializer(categorys, many = True)
        return Response(serializers.data, status=status.HTTP_200_OK)
    if request.method == 'POST':
        serializers = CategorySerializer(data=request.data)
        if serializers.is_valid(): 
            serializers.save()
            return Response(serializers.data, status=status.HTTP_201_CREATED)
        
    return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['GET', 'PUT', 'DELETE'])
def view_specific_category(request, pk):
    category = get_object_or_404(CategoryModel, pk = pk)
    if request.method == 'GET':
        serializers = CategorySerializer(category)
        return Response(serializers.data, status=status.HTTP_200_OK)

    if request.method == 'PUT':
        serializers = CategorySerializer(category, data = request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_426_UPGRADE_REQUIRED)
    
    if request.method == 'DELETE':
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)