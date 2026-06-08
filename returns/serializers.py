from rest_framework import serializers

from .models import (
    Return,
    ReturnItem,
)


class ReturnItemCreateSerializer(
    serializers.Serializer
):
    variant = serializers.IntegerField()

    quantity = serializers.IntegerField(
        min_value=1
    )

    unit_price = serializers.DecimalField(
        max_digits=12,
        decimal_places=2
    )
    reason = serializers.CharField(
        required=False,
        allow_blank=True
    )


class ReturnCreateSerializer(
    serializers.Serializer
):
    return_type = serializers.ChoiceField(
        choices=[
            "customer",
            "supplier",
        ]
    )

    customer = serializers.IntegerField(
        required=False
    )

    supplier = serializers.IntegerField(
        required=False
    )

    warehouse = serializers.IntegerField()

    return_date = serializers.DateField()

    notes = serializers.CharField(
        required=False,
        allow_blank=True
    )

    items = ReturnItemCreateSerializer(
        many=True
    )

    def validate(self, attrs):

        return_type = attrs["return_type"]

        if (
            return_type == "customer"
            and not attrs.get("customer")
        ):
            raise serializers.ValidationError(
                "Customer is required"
            )

        if (
            return_type == "supplier"
            and not attrs.get("supplier")
        ):
            raise serializers.ValidationError(
                "Supplier is required"
            )

        return attrs
    
class ReturnItemSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = ReturnItem
        fields = "__all__"


class ReturnSerializer(
    serializers.ModelSerializer
):

    items = ReturnItemSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Return
        fields = "__all__"