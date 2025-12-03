from django.urls import path
from product.views import view_category, view_specific_category
urlpatterns = [
    path('', view_category, name="view-category"),
    path('<int:pk>', view_specific_category, name="view-specific-category"),

]