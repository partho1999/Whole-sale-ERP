# suppliers/models.py

from django.db import models

class Supplier(models.Model):

    name = models.CharField(
        max_length=255
    )

    supplier_code = models.CharField(
        max_length=50,
        unique=True,
        blank=True
    )

    phone = models.CharField(
        max_length=20,
        unique=True
    )

    email = models.EmailField(
        blank=True
    )

    address = models.TextField(
        blank=True
    )

    opening_balance = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
    )

    current_balance = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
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
        # 1. On initial creation, copy opening_balance over to current_balance
        if not self.pk or not self.id:
            self.current_balance = self.opening_balance

        # 2. Auto-generate the sequential supplier code safely
        if not self.supplier_code:
            last_supplier = Supplier.objects.order_by('-id').first()
            if last_supplier:
                next_id = last_supplier.id + 1
            else:
                next_id = 1
            
            self.supplier_code = f"SP-{str(next_id).zfill(5)}"

        # 3. Save exactly once to prevent SQLite unique constraints from crashing
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.supplier_code} - {self.name}"
      
class SupplierLedger(models.Model):

    ENTRY_TYPES = [
        ("opening", "Opening"),
        ("purchase", "Purchase"),
        ("payment", "Payment"),
        ("return", "Purchase Return"),
        ("adjustment", "Adjustment"),
    ]

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        related_name="ledger_entries",
    )

    entry_type = models.CharField(
        max_length=20,
        choices=ENTRY_TYPES,
    )

    debit = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
    )

    credit = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
    )

    balance_after = models.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    reference_type = models.CharField(
        max_length=50,
        blank=True,
        db_index=True,
    )

    reference_id = models.PositiveBigIntegerField(
        null=True,
        blank=True,
        db_index=True,
    )

    remarks = models.TextField(
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return (
            f"{self.supplier.name} - "
            f"{self.entry_type} - "
            f"{self.balance_after}"
        )