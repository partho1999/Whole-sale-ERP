from django.contrib import admin

from .models import (
    Customer,
    CustomerLedger,
)


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = (
        "customer_code",
        "name",
        "phone",
        "current_balance",
        "credit_limit",
        "is_active",
    )

    search_fields = (
        "customer_code",
        "name",
        "phone",
    )


@admin.register(CustomerLedger)
class CustomerLedgerAdmin(admin.ModelAdmin):
    list_display = (
        "customer",
        "entry_type",
        "debit",
        "credit",
        "balance_after",
        "created_at",
    )