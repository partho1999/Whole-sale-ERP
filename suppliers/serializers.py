from rest_framework import serializers

from .models import (
    Supplier,
    SupplierLedger
)

class SupplierSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = Supplier
        fields = "__all__"
        # Protect system-generated and balance fields from direct user modification
        read_only_fields = [
            "id",
            "supplier_code",
            "current_balance",
            "created_at",
            "updated_at",
        ]

class SupplierLedgerSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = SupplierLedger
        fields = "__all__"
        read_only_fields = [
            "id",
            "created_at",
        ]