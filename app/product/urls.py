from django.urls import path
from app.product.views import (
    category_list_create, category_detail,
    type_list_create, type_detail,
    ProductAPIView, ProductCreateAPIView, 
    ProductRetrieveAPIView, ProductUpdateAPIView, 
    ProductDeleteAPIView
)

urlpatterns = [
    # Category CRUD URLs
    path("categories/", category_list_create, name='category-list-create'),
    path("categories/<int:pk>/", category_detail, name='category-detail'),
    
    # Types CRUD URLs
    path("types/", type_list_create, name='type-list-create'),
    path("types/<int:pk>/", type_detail, name='type-detail'),
    
    # Product CRUD URLs (классовые view)
    path("product-list", ProductAPIView.as_view(), name='product-list'),
    path("product-create", ProductCreateAPIView.as_view(), name='create'),
    path("product-detail/<uuid:uuid>/", ProductRetrieveAPIView.as_view(), name='detail'),
    path("product-update/<uuid:uuid>/update", ProductUpdateAPIView.as_view(), name='update'),
    path("product-delete/<uuid:uuid>/delete", ProductDeleteAPIView.as_view(), name='delete'),
]
