from rest_framework import serializers

from inventory.models import (
    Stock,
    StockTransaction,
)
from customers.models import Customer
from suppliers.models import Supplier
from customers.models import CustomerLedger
from suppliers.models import SupplierLedger

class StockReportSerializer(
    serializers.ModelSerializer
):

    variant_name = serializers.CharField(
        source="variant.name",
        read_only=True,
    )

    warehouse_name = serializers.CharField(
        source="warehouse.name",
        read_only=True,
    )

    class Meta:
        model = Stock

        fields = [
            "id",
            "warehouse",
            "warehouse_name",
            "variant",
            "variant_name",
            "quantity",
            "updated_at",
        ]


class StockLedgerSerializer(
    serializers.ModelSerializer
):

    variant_name = serializers.CharField(
        source="variant.name",
        read_only=True,
    )

    warehouse_name = serializers.CharField(
        source="warehouse.name",
        read_only=True,
    )

    class Meta:
        model = StockTransaction

        fields = "__all__"

class CustomerDueSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = Customer

        fields = [
            "id",
            "customer_code",
            "name",
            "phone",
            "credit_limit",
            "current_balance",
        ]

class SupplierDueSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = Supplier

        fields = [
            "id",
            "supplier_code",
            "name",
            "phone",
            "current_balance",
        ]

class CustomerLedgerSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = CustomerLedger
        fields = "__all__"

class SupplierLedgerSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = SupplierLedger
        fields = "__all__"

class StockLedgerSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = StockTransaction
        fields = "__all__"