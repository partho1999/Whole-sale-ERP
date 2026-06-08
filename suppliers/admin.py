from django.contrib import admin

from .models import (
    Supplier,
    SupplierLedger,
)


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = (
        "supplier_code",
        "name",
        "phone",
        "current_balance",
        "is_active",
    )


@admin.register(SupplierLedger)
class SupplierLedgerAdmin(admin.ModelAdmin):
    list_display = (
        "supplier",
        "entry_type",
        "debit",
        "credit",
        "balance_after",
        "created_at",
    )