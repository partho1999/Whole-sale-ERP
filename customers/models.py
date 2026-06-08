# customers/models.py

from django.db import models

class Customer(models.Model):

    CUSTOMER_TYPES = [
        ("retailer", "Retailer"),
        ("dealer", "Dealer"),
        ("distributor", "Distributor"),
    ]

    name = models.CharField(
        max_length=255
    )

    customer_code = models.CharField(
        max_length=50,
        unique=True,
        blank=True
    )

    customer_type = models.CharField(
        max_length=20,
        choices=CUSTOMER_TYPES,
        default="retailer",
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

    trade_license_no = models.CharField(
        max_length=100,
        blank=True
    )

    credit_limit = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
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
        if not self.pk or not self.id:
            self.current_balance = self.opening_balance
        if not self.customer_code:
            # Look up the highest existing ID right now to calculate the next sequence number
            last_customer = Customer.objects.order_by('-id').first()
            if last_customer:
                next_id = last_customer.id + 1
            else:
                next_id = 1
            
            # Format to CM- followed by 5 digits padded with zeros (e.g., CM-00001)
            self.customer_code = f"CM-{str(next_id).zfill(5)}"

        # Save ONLY ONCE. This allows Django to safely perform a standard INSERT operation.
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.customer_code} - {self.name}"
    
class CustomerLedger(models.Model):

    ENTRY_TYPES = [
        ("opening", "Opening"),
        ("invoice", "Invoice"),
        ("payment", "Payment"),
        ("return", "Return"),
        ("adjustment", "Adjustment"),
    ]

    customer = models.ForeignKey(
        Customer,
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
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )