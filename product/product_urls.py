from django.urls import path
from product.views import view_products, view_spacific_products
urlpatterns = [
    path('', view_products, name="products"),
    path('<int:pk>', view_spacific_products, name="spacific-products"),
]