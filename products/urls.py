from django.urls import path
from .views import (
    # Brand Views
    BrandListAPIView, BrandCreateAPIView, BrandDetailAPIView, BrandUpdateAPIView, BrandDeleteAPIView,
    
    # Category Views
    CategoryListAPIView, CategoryCreateAPIView, CategoryDetailAPIView, CategoryUpdateAPIView, CategoryDeleteAPIView,
    
    # Product Views
    ProductListAPIView, ProductCreateAPIView, ProductDetailAPIView, ProductUpdateAPIView, ProductDeleteAPIView,
    
    # Product Variant Views
    ProductVariantListAPIView, ProductVariantCreateAPIView, ProductVariantDetailAPIView, ProductVariantUpdateAPIView, ProductVariantDeleteAPIView
)

urlpatterns = [
    # ==========================================
    # 1. BRAND PATHS
    # ==========================================
    path("brands/", BrandListAPIView.as_view(), name="brand-list"),
    path("brands/create/", BrandCreateAPIView.as_view(), name="brand-create"),
    path("brands/<int:pk>/", BrandDetailAPIView.as_view(), name="brand-detail"),
    path("brands/<int:pk>/update/", BrandUpdateAPIView.as_view(), name="brand-update"),
    path("brands/<int:pk>/delete/", BrandDeleteAPIView.as_view(), name="brand-delete"),

    # ==========================================
    # 2. CATEGORY PATHS
    # ==========================================
    path("categories/", CategoryListAPIView.as_view(), name="category-list"),
    path("categories/create/", CategoryCreateAPIView.as_view(), name="category-create"),
    path("categories/<int:pk>/", CategoryDetailAPIView.as_view(), name="category-detail"),
    path("categories/<int:pk>/update/", CategoryUpdateAPIView.as_view(), name="category-update"),
    path("categories/<int:pk>/delete/", CategoryDeleteAPIView.as_view(), name="category-delete"),

    # ==========================================
    # 3. PRODUCT PATHS
    # ==========================================
    path("", ProductListAPIView.as_view(), name="product-list"),
    path("create/", ProductCreateAPIView.as_view(), name="product-create"),
    path("<int:pk>/", ProductDetailAPIView.as_view(), name="product-detail"),
    path("<int:pk>/update/", ProductUpdateAPIView.as_view(), name="product-update"),
    path("<int:pk>/delete/", ProductDeleteAPIView.as_view(), name="product-delete"),

    # ==========================================
    # 4. PRODUCT VARIANT PATHS
    # ==========================================
    path("variants/", ProductVariantListAPIView.as_view(), name="variant-list"),
    path("variants/create/", ProductVariantCreateAPIView.as_view(), name="variant-create"),
    path("variants/<int:pk>/", ProductVariantDetailAPIView.as_view(), name="variant-detail"),
    path("variants/<int:pk>/update/", ProductVariantUpdateAPIView.as_view(), name="variant-update"),
    path("variants/<int:pk>/delete/", ProductVariantDeleteAPIView.as_view(), name="variant-delete"),
]