from django.db import models

from inventory.models import Warehouse
from products.models import ProductVariant


class StockAdjustment(models.Model):

    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("confirmed", "Confirmed"),
    ]

    ADJUSTMENT_TYPES = [
        ("damage", "Damage"),
        ("loss", "Loss"),
        ("found", "Found"),
        ("correction", "Correction"),
    ]

    adjustment_no = models.CharField(
        max_length=50,
        unique=True,
    )

    warehouse = models.ForeignKey(
        Warehouse,
        on_delete=models.PROTECT,
    )

    adjustment_type = models.CharField(
        max_length=20,
        choices=ADJUSTMENT_TYPES,
    )

    notes = models.TextField(
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="draft",
    )

    created_by = models.ForeignKey(
        "accounts.User",
        on_delete=models.SET_NULL,
        null=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )


class StockAdjustmentItem(models.Model):

    adjustment = models.ForeignKey(
        StockAdjustment,
        on_delete=models.CASCADE,
        related_name="items",
    )

    variant = models.ForeignKey(
        ProductVariant,
        on_delete=models.PROTECT,
    )

    quantity = models.PositiveIntegerField()

    reason = models.CharField(
        max_length=255,
        blank=True,
    )