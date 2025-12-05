from django_filters.rest_framework import FilterSet
from product.models import ProductModel

class ProductFilter(FilterSet):
    class Meta:
        model = ProductModel
        fields = {
            'category_id' : ['exact'],
            'price' : ['gt', 'lt']
        }