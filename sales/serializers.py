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

    sale_id = serializers.CharField(
        source="sale.id"
    )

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
            "sale_id",
            "customer_name",
            "customer_phone",
            "total",
        ]

class SaleInvoiceDetailSerializer(
    serializers.ModelSerializer
):

    sale_no = serializers.CharField(
        source="sale.sale_no",
        read_only=True,
    )

    customer_id = serializers.IntegerField(
        source="sale.customer.id",
        read_only=True,
    )

    customer_name = serializers.CharField(
        source="sale.customer.name",
        read_only=True,
    )

    customer_phone = serializers.CharField(
        source="sale.customer.phone",
        read_only=True,
    )

    customer_address = serializers.CharField(
        source="sale.customer.address",
        read_only=True,
    )

    sale_date = serializers.DateField(
        source="sale.sale_date",
        read_only=True,
    )

    subtotal = serializers.DecimalField(
        source="sale.subtotal",
        max_digits=12,
        decimal_places=2,
        read_only=True,
    )

    discount = serializers.DecimalField(
        source="sale.discount",
        max_digits=12,
        decimal_places=2,
        read_only=True,
    )

    total = serializers.DecimalField(
        source="sale.total",
        max_digits=12,
        decimal_places=2,
        read_only=True,
    )

    paid_amount = serializers.DecimalField(
        source="sale.paid_amount",
        max_digits=12,
        decimal_places=2,
        read_only=True,
    )

    due_amount = serializers.DecimalField(
        source="sale.due_amount",
        max_digits=12,
        decimal_places=2,
        read_only=True,
    )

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
            "sale_no",

            "customer_id",
            "customer_name",
            "customer_phone",
            "customer_address",

            "sale_date",

            "subtotal",
            "discount",
            "total",
            "paid_amount",
            "due_amount",

            "items",
        ]