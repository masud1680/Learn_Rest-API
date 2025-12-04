from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework import routers
from product import views
routers = DefaultRouter()
routers.register('products', views.ProductViewSet)
routers.register('categorys', views.CategoryViewSet)

urlpatterns = routers.urls

# urlpatterns = [
#     path('', include('router.urls')),

#     # you can use other any type of urls
#     # path('categorys/', include('product.category_urls')),
# ]
