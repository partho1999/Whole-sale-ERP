from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework.exceptions import ValidationError

from .models import Purchase

from .serializers import (
    PurchaseCreateSerializer,
    PurchaseSerializer,
    PurchaseUpdateSerializer,
)

from .services import (
    create_purchase,
    confirm_purchase,
    update_purchase,
    delete_purchase,
)


# -------------------------
# CREATE DRAFT PURCHASE
# -------------------------
class PurchaseCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = PurchaseCreateSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        purchase = create_purchase(
            **serializer.validated_data,
            user=request.user,
        )

        return Response(
            PurchaseSerializer(
                purchase
            ).data,
            status=status.HTTP_201_CREATED,
        )


# -------------------------
# LIST PURCHASES
# -------------------------
class PurchaseListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        purchases = (
            Purchase.objects
            .select_related(
                "supplier",
                "warehouse",
            )
            .prefetch_related(
                "items"
            )
            .order_by("-id")
        )

        serializer = PurchaseSerializer(
            purchases,
            many=True,
        )

        return Response(serializer.data)


# -------------------------
# GET SINGLE PURCHASE
# -------------------------
class PurchaseRetrieveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        purchase = get_object_or_404(
            Purchase.objects
            .select_related(
                "supplier",
                "warehouse",
            )
            .prefetch_related(
                "items"
            ),
            pk=pk,
        )

        serializer = PurchaseSerializer(
            purchase
        )

        return Response(serializer.data)


# -------------------------
# UPDATE DRAFT PURCHASE
# -------------------------
class PurchaseUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated] 

    def put(self, request, pk):

        purchase = get_object_or_404(
            Purchase,
            pk=pk,
        )

        serializer = PurchaseUpdateSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        try:
            purchase = update_purchase(
                purchase=purchase,
                **serializer.validated_data,
            )

        except ValidationError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            PurchaseSerializer(
                purchase
            ).data
        )


# -------------------------
# CONFIRM PURCHASE (POST STOCK + LEDGER)
# -------------------------
class PurchaseConfirmAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        purchase = get_object_or_404(
            Purchase,
            pk=pk,
        )

        try:
            purchase = confirm_purchase(
                purchase=purchase,
                user=request.user,
            )

        except ValidationError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {
                "message": "Purchase confirmed successfully",
                "purchase_id": purchase.id,
            }
        )


# -------------------------
# DELETE DRAFT PURCHASE ONLY
# -------------------------
class PurchaseDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]
    
    def delete(self, request, pk):

        purchase = get_object_or_404(
            Purchase,
            pk=pk,
        )

        try:
            delete_purchase(
                purchase=purchase,
            )

        except ValidationError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {
                "message": "Purchase deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT,
        )