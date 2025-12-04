from django.shortcuts import get_object_or_404
from product.models import ProductModel, CategoryModel
from product.serializers import ProductSerializers, CategorySerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

# Create your views here.
        
class ViewProducts(ListCreateAPIView):
    queryset = ProductModel.objects.all()
    serializer_class = ProductSerializers

    # def get_queryset(self):
    #     return ProductModel.objects.all()
    
    # def get_serializer_class(self):
    #     return ProductSerializers

    def get_serializer_context(self):
        return {"request" : self.request}


    
class ViewSpacificProduct(RetrieveUpdateDestroyAPIView):
    queryset = ProductModel.objects.all()
    serializer_class = ProductSerializers

    def delete(self, request, pk):
        product = get_object_or_404(ProductModel, pk=pk)
        if(product.stock > 10):
            return Response({"message" : "Product with stock more than 10 can not be deleted!!"})
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

class ViewCategory(ListCreateAPIView):
    queryset = CategoryModel.objects.all()
    serializer_class = CategorySerializer
    


class ViewSpecificCategory(RetrieveUpdateDestroyAPIView):
    queryset = CategoryModel.objects.all()
    serializer_class = CategorySerializer
    
