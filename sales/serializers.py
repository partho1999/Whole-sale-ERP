from rest_framework import serializers

from .models import(
    Sale, 
    SaleItem, 
    SaleInvoice,
) 


class SaleItemCreateSerializer(serializers.Serializer):

    variant = serializers.IntegerField()

    quantity = serializers.IntegerField(min_value=1)

    unit_price = serializers.DecimalField(
        max_digits=12,
        decimal_places=2
    )


class SaleCreateSerializer(serializers.Serializer):

    customer = serializers.IntegerField()
    warehouse = serializers.IntegerField()
    sale_date = serializers.DateField()

    discount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    paid_amount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    items = SaleItemCreateSerializer(many=True)


class SaleItemSerializer(serializers.ModelSerializer):

    class Meta:
        model = SaleItem
        fields = "__all__"


class SaleSerializer(serializers.ModelSerializer):

    items = SaleItemSerializer(many=True, read_only=True)

    class Meta:
        model = Sale
        fields = "__all__"

class SaleInvoiceSerializer(
    serializers.ModelSerializer
):

    sale_no = serializers.CharField(
        source="sale.sale_no"
    )

    customer_name = serializers.CharField(
        source="sale.customer.name"
    )

    customer_phone = serializers.CharField(
        source="sale.customer.phone"
    )

    total = serializers.DecimalField(
        source="sale.total",
        max_digits=12,
        decimal_places=2,
        read_only=True,
    )

    class Meta:

        model = SaleInvoice

        fields = [
            "id",
            "invoice_no",
            "invoice_date",
            "sale_no",
            "customer_name",
            "customer_phone",
            "total",
        ]

class SaleInvoiceDetailSerializer(
    serializers.ModelSerializer
):

    items = SaleItemSerializer(
        source="sale.items",
        many=True,
        read_only=True,
    )

    class Meta:

        model = SaleInvoice

        fields = [
            "id",
            "invoice_no",
            "invoice_date",
            "sale",
            "items",
        ]