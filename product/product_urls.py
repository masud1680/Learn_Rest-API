from django.urls import path
from product import views
urlpatterns = [
    path('', views.ViewProducts.as_view(), name="products"),
    path('<int:pk>', views.ViewSpacificproduct.as_view(), name="spacific-products"),
]