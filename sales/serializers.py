from rest_framework import serializers

from .models import Sale, SaleItem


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