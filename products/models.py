import random
from django.db import models
import string


class Brand(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name
    
    
class Product(models.Model):
    name = models.CharField(
        max_length=200
    )
    sku = models.CharField(
        max_length=100,
        blank=True,
        help_text="Automatically generated base product code prefix."
    )
    brand = models.ForeignKey(
        Brand,
        on_delete=models.PROTECT,
        related_name="products"
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products"
    )
    description = models.TextField(
        blank=True
    )
    image = models.ImageField(
        upload_to="products/",
        null=True,
        blank=True
    )
    is_active = models.BooleanField(
        default=True
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now=True
    )

    def save(self, *args, **kwargs):
        """
        Generates a human-readable base product code prefix on save.
        Example: Brand 'Apex Leather', Product 'Classic Oxford' -> APX-CLA
        """
        if not self.sku:
            # Extract first letters of up to 3 words from brand name
            brand_prefix = "".join([word[0] for word in self.brand.name.split()]).upper()[:3]
            # Extract first letters of up to 3 words from product name
            prod_prefix = "".join([word[0] for word in self.name.split()]).upper()[:3]
            
            # Fallback methods if names are brief single words
            if len(brand_prefix) < 3: 
                brand_prefix = self.brand.name[:3].upper()
            if len(prod_prefix) < 3: 
                prod_prefix = self.name[:3].upper()
                
            self.sku = f"{brand_prefix}-{prod_prefix}"
            
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
    
    
class ProductVariant(models.Model):
    product = models.ForeignKey(
        'Product',  # String syntax avoids circular/ordering issues if Product is below
        on_delete=models.CASCADE,
        related_name="variants"
    )
    size = models.CharField(
        max_length=10
    )
    color = models.CharField(
        max_length=30
    )
    variant_sku = models.CharField(
        max_length=100,
        unique=True,
        blank=True,
        help_text="Unique warehouse SKU (Base-Color-Size)."
    )
    barcode = models.CharField(
        max_length=100,
        unique=True,
        blank=True,
        help_text="Automatically generated 8-character alphanumeric code."
    )
    wholesale_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    retail_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )
    minimum_stock = models.PositiveIntegerField(
        default=5
    )
    is_active = models.BooleanField(
        default=True
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = (
            "product",
            "size",
            "color"
        )

    def save(self, *args, **kwargs):
        """
        Generates an internal tracking SKU and an 8-character 
        alphanumeric barcode (letters + digits) prior to record creation.
        """
        # 1. Alphanumeric Barcode engine (8 characters long)
        if not self.barcode:
            # Combines uppercase English letters (A-Z) and numbers (0-9)
            allowed_characters = string.ascii_uppercase + string.digits
            # Picks 8 characters randomly from the pool and merges them
            self.barcode = "".join(random.choices(allowed_characters, k=8))

        # 2. Complete Variant SKU Engine (Base SKU + Color Prefix + Size)
        if not self.variant_sku:
            # Clean up color formatting to remove accidental spaces
            color_prefix = "".join(self.color.split())[:3].upper()
            self.variant_sku = f"{self.product.sku}-{color_prefix}-{self.size}"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.variant_sku} ({self.barcode})"