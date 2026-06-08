from rest_framework import serializers

from .models import (
    Purchase,
    PurchaseItem,
)


class PurchaseItemCreateSerializer(
    serializers.Serializer
):
    variant = serializers.IntegerField()

    quantity = serializers.IntegerField(
        min_value=1
    )

    unit_cost = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
    )


class PurchaseCreateSerializer(
    serializers.Serializer
):
    supplier = serializers.IntegerField()

    warehouse = serializers.IntegerField()

    purchase_date = serializers.DateField()

    discount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
    )

    paid_amount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
    )

    notes = serializers.CharField(
        required=False,
        allow_blank=True,
        default="",
    )

    items = PurchaseItemCreateSerializer(
        many=True
    )


class PurchaseUpdateSerializer(
    serializers.Serializer
):
    supplier = serializers.IntegerField()

    warehouse = serializers.IntegerField()

    purchase_date = serializers.DateField()

    discount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
    )

    paid_amount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
    )

    notes = serializers.CharField(
        required=False,
        allow_blank=True,
        default="",
    )

    items = PurchaseItemCreateSerializer(
        many=True
    )


class PurchaseItemSerializer(
    serializers.ModelSerializer
):

    variant_name = serializers.CharField(
        source="variant.variant_name",
        read_only=True,
    )

    variant_sku = serializers.CharField(
        source="variant.sku",
        read_only=True,
    )

    variant_barcode = serializers.CharField(
        source="variant.barcode",
        read_only=True,
    )

    class Meta:
        model = PurchaseItem

        fields = [
            "id",
            "variant",
            "variant_name",
            "variant_sku",
            "variant_barcode",
            "quantity",
            "unit_cost",
            "total_cost",
        ]


class PurchaseSerializer(
    serializers.ModelSerializer
):

    supplier_name = serializers.CharField(
        source="supplier.name",
        read_only=True,
    )

    warehouse_name = serializers.CharField(
        source="warehouse.name",
        read_only=True,
    )

    items = PurchaseItemSerializer(
        many=True,
        read_only=True,
    )

    class Meta:
        model = Purchase

        fields = [
            "id",
            "purchase_no",
            "supplier",
            "supplier_name",
            "warehouse",
            "warehouse_name",
            "purchase_date",
            "subtotal",
            "discount",
            "total",
            "paid_amount",
            "due_amount",
            "status",
            "notes",
            "confirmed_by",
            "confirmed_at",
            "created_at",
            "updated_at",
            "items",
        ]