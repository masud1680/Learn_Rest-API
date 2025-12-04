from django.shortcuts import get_object_or_404
from product.models import ProductModel, CategoryModel
from product.serializers import ProductSerializers, CategorySerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView


# Create your views here.




class ViewProducts(APIView):
    def get(self, request):
        products = ProductModel.objects.all()
        serializers = ProductSerializers(products, many=True, context={'request' : request})
        return Response(serializers.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        serializer = ProductSerializers(data= request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
        


class ViewSpacificproduct(APIView):
    def get(self, request, pk):
        product = get_object_or_404(ProductModel, pk=pk)
        serializer = ProductSerializers(product, context={"request": request})
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, pk):
        product = get_object_or_404(ProductModel, pk=pk)
        serializer = ProductSerializers(product, data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_426_UPGRADE_REQUIRED)
    def delete(self, request, pk):
        product = get_object_or_404(ProductModel, pk=pk)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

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

class ViewCategory(APIView):
    def get(self,request):
        categorys = CategoryModel.objects.all()
        serializer = CategorySerializer(categorys, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def post(self,request):
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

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
    

class ViewSpecificCategory(APIView):
    def get(self, request, pk):
        category = get_object_or_404(CategoryModel, pk=pk)
        serializer = CategorySerializer(category)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self, request, pk):
        category = get_object_or_404(CategoryModel, pk=pk)
        serializer = CategorySerializer(category , data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_426_UPGRADE_REQUIRED)
    def delete(self, request, pk):
        category = get_object_or_404(CategoryModel, pk=pk)
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
