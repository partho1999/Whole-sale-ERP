from rest_framework import serializers

from .models import (
    Warehouse,
    Stock,
    StockTransaction,
)


class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = ['id', 'name', 'code', 'address', 'is_active', 'created_at']
        # 'code' is now read-only alongside 'id' and 'created_at'
        read_only_fields = ['id', 'code', 'created_at']

class StockSerializer(serializers.ModelSerializer):
    variant_name = serializers.CharField(
        source="variant.variant_name",
        read_only=True,
    )

    warehouse_name = serializers.CharField(
        source="warehouse.name",
        read_only=True,
    )

    class Meta:
        model = Stock
        fields = "__all__"


class StockTransactionSerializer(serializers.ModelSerializer):
    variant_name = serializers.CharField(
        source="variant.variant_name",
        read_only=True,
    )

    warehouse_name = serializers.CharField(
        source="warehouse.name",
        read_only=True,
    )

    class Meta:
        model = StockTransaction
        fields = "__all__"