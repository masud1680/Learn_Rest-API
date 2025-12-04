from django.urls import path, include
from rest_framework import routers



urlpatterns = [
    path('products/', include('product.product_urls')),
    path('categorys/', include('product.category_urls')),
]
