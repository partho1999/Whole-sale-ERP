from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import (
    IsAuthenticated,
)

from .models import StockAdjustment

from .serializers import (
    StockAdjustmentCreateSerializer,
    StockAdjustmentSerializer,
)

from .services import (
    create_adjustment,
    confirm_adjustment,
    delete_adjustment,
)


class StockAdjustmentCreateAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def post(self, request):

        serializer = (
            StockAdjustmentCreateSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        adjustment = create_adjustment(
            **serializer.validated_data,
            user=request.user,
        )

        return Response(
            StockAdjustmentSerializer(
                adjustment
            ).data,
            status=status.HTTP_201_CREATED,
        )


class StockAdjustmentListAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        adjustments = (
            StockAdjustment.objects
            .prefetch_related("items")
            .order_by("-id")
        )

        serializer = (
            StockAdjustmentSerializer(
                adjustments,
                many=True,
            )
        )

        return Response(
            serializer.data
        )


class StockAdjustmentRetrieveAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
        pk,
    ):

        adjustment = (
            get_object_or_404(
                StockAdjustment.objects.prefetch_related(
                    "items"
                ),
                pk=pk,
            )
        )

        serializer = (
            StockAdjustmentSerializer(
                adjustment
            )
        )

        return Response(
            serializer.data
        )


class StockAdjustmentConfirmAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request,
        pk,
    ):

        adjustment = (
            get_object_or_404(
                StockAdjustment,
                pk=pk,
            )
        )

        adjustment = confirm_adjustment(
            adjustment=adjustment,
            user=request.user,
        )

        return Response(
            {
                "message":
                "Adjustment confirmed successfully",
                "adjustment_id":
                adjustment.id,
            }
        )


class StockAdjustmentDeleteAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def delete(
        self,
        request,
        pk,
    ):

        adjustment = (
            get_object_or_404(
                StockAdjustment,
                pk=pk,
            )
        )

        delete_adjustment(
            adjustment=adjustment,
        )

        return Response(
            {
                "message":
                "Adjustment deleted successfully"
            }
        )