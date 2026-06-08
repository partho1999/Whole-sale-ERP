from django.contrib import admin
from .models import CustomerPayment, SupplierPayment


@admin.register(CustomerPayment)
class CustomerPaymentAdmin(admin.ModelAdmin):
    # Columns to display in the admin list view
    list_display = (
        "payment_no",
        "customer",
        "payment_date",
        "amount",
        "payment_method",
        "created_at",
    )
    
    # Filter sidebar options
    list_filter = (
        "payment_method",
        "payment_date",
        "created_at",
    )
    
    # Search bar configuration (covers receipt #, name, and reference details)
    search_fields = (
        "payment_no",
        "customer__name",  # Assumes Customer model has a 'name' field
        "reference",
    )
    
    # Prevents huge dropdown menus for database performance
    raw_id_fields = ("customer", "created_by")
    
    # Keep historical timestamps strictly uneditable
    readonly_fields = ("created_at",)
    
    # Default ordering (newest payments first)
    ordering = ("-payment_date", "-created_at")


@admin.register(SupplierPayment)
class SupplierPaymentAdmin(admin.ModelAdmin):
    # Columns to display in the admin list view
    list_display = (
        "payment_no",
        "supplier",
        "payment_date",
        "amount",
        "payment_method",
        "created_at",
    )
    
    # Filter sidebar options
    list_filter = (
        "payment_method",
        "payment_date",
        "created_at",
    )
    
    # Search bar configuration
    search_fields = (
        "payment_no",
        "supplier__name",  # Assumes Supplier model has a 'name' field
        "reference",
    )
    
    # Prevents huge dropdown menus for database performance
    raw_id_fields = ("supplier", "created_by")
    
    # Keep historical timestamps strictly uneditable
    readonly_fields = ("created_at",)
    
    # Default ordering (newest payments first)
    ordering = ("-payment_date", "-created_at")