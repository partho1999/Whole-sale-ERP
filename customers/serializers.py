from rest_framework import serializers

from .models import (
    Customer,
    CustomerLedger,
)

class CustomerSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = Customer
        fields = "__all__"
        # Protect system-generated fields from user input
        read_only_fields = [
            "id",
            "customer_code",
            "current_balance",
            "created_at",
            "updated_at",
        ]

class CustomerLedgerSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = CustomerLedger
        fields = "__all__"
        read_only_fields = [
            "id",
            "created_at",
        ]