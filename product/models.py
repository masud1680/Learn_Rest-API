from django.db import models

# Create your models here.


class CategoryModel(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class ProductModel(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    image = models.ImageField(
        upload_to="products/images/", blank=True, null=True)
    category = models.ForeignKey(
        CategoryModel, on_delete=models.CASCADE, related_name="products")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-id',]

    def __str__(self):
        return self.name
    

class ReviewModel(models.Model):
    product = models.ForeignKey(ProductModel,  on_delete=models.CASCADE)
    name = models.CharField(max_length=250)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    


# step to build an API
# Model
# Serializer
# Viewset
# router

"""
<Product: Laptop> id, name
product_id
product_name
"""