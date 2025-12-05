from rest_framework import serializers
from product.models import ProductModel, CategoryModel, ReviewModel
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
    

    price_with_tax = serializers.SerializerMethodField(
        method_name='calculate_tax'
    )

    def calculate_tax(self, product):
        return round(product.price * Decimal(1.1), 2)


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewModel
        fields = ['id', 'name', 'description']
    
    def create(self, validated_data):
        product_id = self.context['product_id']
        return ReviewModel.objects.create(product_id = product_id, **validated_data)

