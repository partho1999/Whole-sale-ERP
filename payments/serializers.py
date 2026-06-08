from rest_framework import serializers

from .models import (
    CustomerPayment,
    SupplierPayment,
)


class CustomerPaymentCreateSerializer(
    serializers.Serializer
):

    customer = serializers.IntegerField()

    payment_date = serializers.DateField()

    amount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    payment_method = serializers.CharField()

    reference = serializers.CharField(
        required=False,
        allow_blank=True
    )

    notes = serializers.CharField(
        required=False,
        allow_blank=True
    )


class SupplierPaymentCreateSerializer(
    serializers.Serializer
):

    supplier = serializers.IntegerField()

    payment_date = serializers.DateField()

    amount = serializers.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    payment_method = serializers.CharField()

    reference = serializers.CharField(
        required=False,
        allow_blank=True
    )

    notes = serializers.CharField(
        required=False,
        allow_blank=True
    )


class CustomerPaymentSerializer(
    serializers.ModelSerializer
):

    customer_name = serializers.CharField(
        source="customer.name",
        read_only=True
    )

    class Meta:
        model = CustomerPayment
        fields = "__all__"


class SupplierPaymentSerializer(
    serializers.ModelSerializer
):

    supplier_name = serializers.CharField(
        source="supplier.name",
        read_only=True
    )

    class Meta:
        model = SupplierPayment
        fields = "__all__"