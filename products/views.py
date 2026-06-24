from django.http import Http404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

# Import your original dynamic permission engine
from permissions.permissions import DynamicPermission

from .models import Brand, Category, Product, ProductVariant
from .serializers import (
    BrandSerializer, 
    CategorySerializer, 
    ProductSerializer, 
    ProductVariantSerializer
)

# ==========================================
# 1. BRAND VIEWS
# ==========================================

class BrandListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "brand"
    action_code = "view"

    def get(self, request, *args, **kwargs):
        brands = Brand.objects.all()
        serializer = BrandSerializer(brands, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class BrandCreateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "brand"
    action_code = "create"

    def post(self, request, *args, **kwargs):
        serializer = BrandSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BrandDetailAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "brand"
    action_code = "view"

    def _get_object(self, pk):
        try:
            return Brand.objects.get(pk=pk)
        except Brand.DoesNotExist:
            raise Http404

    def get(self, request, pk, *args, **kwargs):
        brand = self._get_object(pk)
        serializer = BrandSerializer(brand)
        return Response(serializer.data, status=status.HTTP_200_OK)


class BrandUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "brand"
    action_code = "update"

    def _get_object(self, pk):
        try:
            return Brand.objects.get(pk=pk)
        except Brand.DoesNotExist:
            raise Http404

    def put(self, request, pk, *args, **kwargs):
        brand = self._get_object(pk)
        serializer = BrandSerializer(brand, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BrandDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "brand"
    action_code = "delete"

    def _get_object(self, pk):
        try:
            return Brand.objects.get(pk=pk)
        except Brand.DoesNotExist:
            raise Http404

    def delete(self, request, pk, *args, **kwargs):
        brand = self._get_object(pk)
        brand.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ==========================================
# 2. CATEGORY VIEWS
# ==========================================

class CategoryListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "category"
    action_code = "view"

    def get(self, request, *args, **kwargs):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CategoryCreateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "category"
    action_code = "create"

    def post(self, request, *args, **kwargs):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CategoryDetailAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "category"
    action_code = "view"

    def _get_object(self, pk):
        try:
            return Category.objects.get(pk=pk)
        except Category.DoesNotExist:
            raise Http404

    def get(self, request, pk, *args, **kwargs):
        category = self._get_object(pk)
        serializer = CategorySerializer(category)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CategoryUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "category"
    action_code = "update"

    def _get_object(self, pk):
        try:
            return Category.objects.get(pk=pk)
        except Category.DoesNotExist:
            raise Http404

    def put(self, request, pk, *args, **kwargs):
        category = self._get_object(pk)
        serializer = CategorySerializer(category, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CategoryDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "category"
    action_code = "delete"

    def _get_object(self, pk):
        try:
            return Category.objects.get(pk=pk)
        except Category.DoesNotExist:
            raise Http404

    def delete(self, request, pk, *args, **kwargs):
        category = self._get_object(pk)
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ==========================================
# 3. PRODUCT VIEWS
# ==========================================

class ProductListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "product"
    action_code = "view"

    def get(self, request, *args, **kwargs):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProductCreateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "product"
    action_code = "create"

    def post(self, request, *args, **kwargs):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDetailAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "product"
    action_code = "view"

    def _get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            raise Http404

    def get(self, request, pk, *args, **kwargs):
        product = self._get_object(pk)
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProductUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "product"
    action_code = "update"

    def _get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            raise Http404

    def put(self, request, pk, *args, **kwargs):
        product = self._get_object(pk)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "product"
    action_code = "delete"

    def _get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            raise Http404

    def delete(self, request, pk, *args, **kwargs):
        product = self._get_object(pk)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ==========================================
# 4. PRODUCT VARIANT VIEWS
# ==========================================

class ProductVariantListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "product_variant"
    action_code = "view"

    def get(self, request, *args, **kwargs):
        variants = ProductVariant.objects.all()
        sku_filter = request.query_params.get('variant_sku', None)
        barcode_filter = request.query_params.get('barcode', None)

        if sku_filter:
            variants = variants.filter(variant_sku__icontains=sku_filter)
        if barcode_filter:
            variants = variants.filter(barcode__icontains=barcode_filter)

        serializer = ProductVariantSerializer(variants, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProductVariantCreateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "product_variant"
    action_code = "create"

    def post(self, request, *args, **kwargs):
        serializer = ProductVariantSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductVariantDetailAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "product_variant"
    action_code = "view"

    def _get_object(self, pk):
        try:
            return ProductVariant.objects.get(pk=pk)
        except ProductVariant.DoesNotExist:
            raise Http404

    def get(self, request, pk, *args, **kwargs):
        variant = self._get_object(pk)
        serializer = ProductVariantSerializer(variant)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProductVariantUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "product_variant"
    action_code = "update"

    def _get_object(self, pk):
        try:
            return ProductVariant.objects.get(pk=pk)
        except ProductVariant.DoesNotExist:
            raise Http404

    def put(self, request, pk, *args, **kwargs):
        variant = self._get_object(pk)
        serializer = ProductVariantSerializer(variant, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductVariantDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "product_variant"
    action_code = "delete"

    def _get_object(self, pk):
        try:
            return ProductVariant.objects.get(pk=pk)
        except ProductVariant.DoesNotExist:
            raise Http404

    def delete(self, request, pk, *args, **kwargs):
        variant = self._get_object(pk)
        variant.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)