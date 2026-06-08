from django.urls import path
from .views import (
    BrandListCreateAPIView, BrandDetailAPIView,
    CategoryListCreateAPIView, CategoryDetailAPIView,
    ProductListCreateAPIView, ProductDetailAPIView,
    ProductVariantListCreateAPIView, ProductVariantDetailAPIView,
)

urlpatterns = [
    # Brands
    path('brands/', BrandListCreateAPIView.as_view(), name='brand-list-create'),
    path('brands/<int:pk>/', BrandDetailAPIView.as_view(), name='brand-detail'),

    # Categories
    path('categories/', CategoryListCreateAPIView.as_view(), name='category-list-create'),
    path('categories/<int:pk>/', CategoryDetailAPIView.as_view(), name='category-detail'),

    # Products
    path('products/', ProductListCreateAPIView.as_view(), name='product-list-create'),
    path('products/<int:pk>/', ProductDetailAPIView.as_view(), name='product-detail'),

    # Product Variants
    path('variants/', ProductVariantListCreateAPIView.as_view(), name='variant-list-create'),
    path('variants/<int:pk>/', ProductVariantDetailAPIView.as_view(), name='variant-detail'),
]