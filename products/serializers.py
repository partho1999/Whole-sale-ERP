from rest_framework import serializers
from .models import Brand, Category, Product, ProductVariant

class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = "__all__"

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"

class ProductVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductVariant
        # We explicitly remove 'product' from validation rules here 
        # because the parent product id doesn't exist yet when validating the nested array
        extra_kwargs = {'product': {'required': False}} 
        fields = "__all__"

class ProductSerializer(serializers.ModelSerializer):
    # 1. Keep required=False so you can optionally pass variants on POST
    variants = ProductVariantSerializer(many=True, required=False)

    class Meta:
        model = Product
        # 2. Replaced "__all__" with an explicit list.
        # This forces "variants" to display at the very bottom on GET requests.
        fields = [
            "id",
            "name",
            "sku",
            "description",
            "image",
            "is_active",
            "created_at",
            "updated_at",
            "brand",
            "category",
            "variants",  # <-- Placed at the very end
        ]

    # 3. Your custom create logic remains perfectly preserved
    def create(self, validated_data):
        # Extract variants data out of the validated product payload
        variants_data = validated_data.pop('variants', [])
        
        # Save the main parent product first
        product = Product.objects.create(**validated_data)
        
        # Loop through and create each size/color child variant linked to the new product
        for variant_data in variants_data:
            ProductVariant.objects.create(product=product, **variant_data)
            
        return product