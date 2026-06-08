# inventory/admin.py

from django.contrib import admin
from .models import (
    Warehouse,
    Stock,
    StockTransaction,
)


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "code",
        "is_active",
    )


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "warehouse",
        "variant",
        "quantity",
    )


@admin.register(StockTransaction)
class StockTransactionAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "transaction_type",
        "warehouse",
        "variant",
        "quantity",
        "created_at",
    )

    list_filter = (
        "transaction_type",
        "warehouse",
    )