# inventory/models.py
from django.db import models
from products.models import ProductVariant
from django.utils.text import slugify

class Warehouse(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(
        max_length=50,
        unique=True,
        blank=True  # Bypasses DRF requirement checking
    )
    address = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.code:
            # 1. Fetch the last created warehouse row based on the primary key
            last_warehouse = Warehouse.objects.order_by('-id').first()
            
            if last_warehouse:
                # 2. Extract the numeric part from the last code (e.g., 'WH-00005' -> 5)
                try:
                    last_number = int(last_warehouse.code.split('-')[1])
                    next_number = last_number + 1
                except (IndexError, ValueError):
                    # Fallback if the last record's code wasn't in the correct format
                    next_number = Warehouse.objects.count() + 1
            else:
                # First record in the table
                next_number = 1

            # 3. Format to WH- followed by 5 digits padded with zeros (e.g., WH-00001)
            self.code = f"WH-{str(next_number).zfill(5)}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Stock(models.Model):
    warehouse = models.ForeignKey(
        Warehouse,
        on_delete=models.CASCADE
    )

    variant = models.ForeignKey(
        ProductVariant,
        on_delete=models.CASCADE
    )

    quantity = models.IntegerField(
        default=0
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        unique_together = (
            "warehouse",
            "variant"
        )

class StockTransaction(models.Model):

    TYPES = [
        ("opening", "Opening"),
        ("purchase", "Purchase"),
        ("sale", "Sale"),
        ("customer_return", "Customer Return"),
        ("supplier_return", "Supplier Return"),
        ("adjustment", "Adjustment"),
        ("transfer_in", "Transfer In"),
        ("transfer_out", "Transfer Out"),
    ]

    warehouse = models.ForeignKey(
        Warehouse,
        on_delete=models.CASCADE
    )

    variant = models.ForeignKey(
        ProductVariant,
        on_delete=models.CASCADE
    )

    transaction_type = models.CharField(
        max_length=30,
        choices=TYPES
    )

    quantity = models.IntegerField()

    before_qty = models.IntegerField()

    after_qty = models.IntegerField()

    reference_type = models.CharField(
        max_length=50,
        blank=True,
        db_index=True
    )

    reference_id = models.PositiveBigIntegerField(
        null=True,
        blank=True,
        db_index=True
    )

    note = models.TextField(
        blank=True
    )

    created_by = models.ForeignKey(
        "accounts.User",
        on_delete=models.SET_NULL,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )