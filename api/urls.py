from django.urls import path, include
from rest_framework_nested import routers
from product import views


router = routers.DefaultRouter()
router.register('products', views.ProductViewSet, basename='view-products')
router.register('categorys', views.CategoryViewSet)

product_router = routers.NestedDefaultRouter(router, 'products', lookup="product")
product_router.register('reviews', views.ReviewViewSet, basename="view-reviews")



urlpatterns = [
    path('', include(router.urls)),
    path('', include(product_router.urls)),

    # you can use other any type of urls
    # path('categorys/', include('product.category_urls')),
]
