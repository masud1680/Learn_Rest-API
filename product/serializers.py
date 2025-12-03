from rest_framework import serializers
from product.models import ProductModel, CategoryModel
from decimal import Decimal




class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoryModel
        fields = '__all__'

class ProductSerializers(serializers.ModelSerializer):
    class Meta:
        model = ProductModel
        fields = ['id', 'name', 'price', 'price_with_tax', 'stock', 'category']

    # show all category ditels
    # category = CategorySerializer() 
    
    #show specific category hyperlink
    category = serializers.HyperlinkedRelatedField(
        queryset =  CategoryModel.objects.all(),
        view_name = 'view-specific-category'
    )

    price_with_tax = serializers.SerializerMethodField(
        method_name='calculate_tax'
    )

    def calculate_tax(self, product):
        return round(product.price * Decimal(1.1), 2)


# class ViewSpecificProductSerializers(serializers.ModelSerializer):
#     class Meta:
#         model = ProductModel
#         fields

