from django.shortcuts import get_object_or_404
from product.models import ProductModel, CategoryModel
from product.serializers import ProductSerializers, CategorySerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet


# Create your views here.
        
class ProductViewSet(ModelViewSet):
    queryset = ProductModel.objects.all()
    serializer_class = ProductSerializers

    def destroy(self, request, *args, **kwargs):
        product = self.get_object()
        if(product.stock > 10):
            return Response({"message" : "Product with stock more than 10 can not be deleted!!"})
        self.perform_destroy(product)
        return Response(status=status.HTTP_204_NO_CONTENT)


    

class CategoryViewSet(ModelViewSet):
    queryset = CategoryModel.objects.all()
    serializer_class = CategorySerializer
    



