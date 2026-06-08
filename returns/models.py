from django.db import models

from customers.models import Customer
from suppliers.models import Supplier
from inventory.models import Warehouse
from products.models import ProductVariant


class Return(models.Model):

    RETURN_TYPES = [
        ("customer", "Customer Return"),
        ("supplier", "Supplier Return"),
    ]

    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled"),
    ]

    return_no = models.CharField(
        max_length=50,
        unique=True,
    )

    return_type = models.CharField(
        max_length=20,
        choices=RETURN_TYPES,
    )

    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
    )

    warehouse = models.ForeignKey(
        Warehouse,
        on_delete=models.PROTECT,
    )

    return_date = models.DateField()

    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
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

    confirmed_at = models.DateTimeField(
        null=True,
        blank=True,
    )

class ReturnItem(models.Model):

    return_obj = models.ForeignKey(
        Return,
        on_delete=models.CASCADE,
        related_name="items",
    )

    variant = models.ForeignKey(
        ProductVariant,
        on_delete=models.PROTECT,
    )

    quantity = models.PositiveIntegerField()

    unit_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    total_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    reason = models.CharField(
        max_length=100,
        blank=True
    )