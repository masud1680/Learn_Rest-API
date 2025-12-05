from django.shortcuts import get_object_or_404
from product.models import ProductModel, CategoryModel, ReviewModel
from product.serializers import ProductSerializers, CategorySerializer, ReviewSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from product.filters import ProductFilter
from rest_framework.filters import SearchFilter, OrderingFilter
from product.paginations import defaultPagination

# Create your views here.
        
class ProductViewSet(ModelViewSet):
    queryset = ProductModel.objects.all()
    serializer_class = ProductSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    # filterset_fields = ['category_id', 'price'] # without using custome filter
    filterset_class = ProductFilter # usig custome filter
    search_fields = ['name', 'description'] 
    # search_fields = ['name', 'description', 'category__name'] # using to try forenkey related field search access
    ordering_fields = ['price', 'created_at']
    pagination_class = defaultPagination


    def destroy(self, request, *args, **kwargs):
        product = self.get_object()
        if(product.stock > 10):
            return Response({"message" : "Product with stock more than 10 can not be deleted!!"})
        self.perform_destroy(product)
        return Response(status=status.HTTP_204_NO_CONTENT)


    

class CategoryViewSet(ModelViewSet):
    queryset = CategoryModel.objects.all()
    serializer_class = CategorySerializer

class ReviewViewSet(ModelViewSet):
    # queryset = ReviewModel.objects.all()
    serializer_class = ReviewSerializer
    def get_queryset(self):
        return ReviewModel.objects.filter(product_id = self.kwargs['product_pk'])

    def get_serializer_context(self):
        return {'product_id' : self.kwargs['product_pk']}
    
    



