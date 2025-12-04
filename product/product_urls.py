from django.urls import path
from product import views
urlpatterns = [
    path('', views.ViewProducts.as_view(), name="products"),
    path('<int:pk>', views.ViewSpacificProduct.as_view(), name="spacific-products"),
]