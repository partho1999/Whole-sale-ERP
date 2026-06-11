from rest_framework import serializers

from .models import (
    StockAdjustment,
    StockAdjustmentItem,
)


class StockAdjustmentItemCreateSerializer(
    serializers.Serializer
):
    variant = serializers.IntegerField()

    quantity = serializers.IntegerField(
        min_value=1
    )

    reason = serializers.CharField(
        required=False,
        allow_blank=True
    )


class StockAdjustmentCreateSerializer(
    serializers.Serializer
):
    warehouse = serializers.IntegerField()

    adjustment_type = serializers.ChoiceField(
        choices=[
            "damage",
            "loss",
            "found",
            "correction",
        ]
    )

    notes = serializers.CharField(
        required=False,
        allow_blank=True,
    )

    items = StockAdjustmentItemCreateSerializer(
        many=True
    )


class StockAdjustmentItemSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = StockAdjustmentItem
        fields = "__all__"


class StockAdjustmentSerializer(
    serializers.ModelSerializer
):

    items = StockAdjustmentItemSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = StockAdjustment
        fields = "__all__"