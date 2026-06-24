from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework.exceptions import ValidationError

# Import your original dynamic permission engine
from permissions.permissions import DynamicPermission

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
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "purchase"
    action_code = "create"

    def post(self, request):
        serializer = PurchaseCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        purchase = create_purchase(
            **serializer.validated_data,
            user=request.user,
        )

        return Response(
            PurchaseSerializer(purchase).data,
            status=status.HTTP_201_CREATED,
        )


# -------------------------
# LIST PURCHASES
# -------------------------
class PurchaseListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "purchase"
    action_code = "view"

    def get(self, request):
        purchases = (
            Purchase.objects
            .select_related("supplier", "warehouse")
            .prefetch_related("items")
            .order_by("-id")
        )

        serializer = PurchaseSerializer(purchases, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# -------------------------
# GET SINGLE PURCHASE
# -------------------------
class PurchaseRetrieveAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "purchase"
    action_code = "view"

    def get(self, request, pk):
        purchase = get_object_or_404(
            Purchase.objects
            .select_related("supplier", "warehouse")
            .prefetch_related("items"),
            pk=pk,
        )

        serializer = PurchaseSerializer(purchase)
        return Response(serializer.data, status=status.HTTP_200_OK)


# -------------------------
# UPDATE DRAFT PURCHASE
# -------------------------
class PurchaseUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission] 
    module_code = "purchase"
    action_code = "update"

    def put(self, request, pk):
        purchase = get_object_or_404(Purchase, pk=pk)
        serializer = PurchaseUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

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

        return Response(PurchaseSerializer(purchase).data, status=status.HTTP_200_OK)


# -------------------------
# CONFIRM PURCHASE (POST STOCK + LEDGER)
# -------------------------
class PurchaseConfirmAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "purchase"
    action_code = "confirm"  # State modification maps to confirm permissions

    def post(self, request, pk):
        purchase = get_object_or_404(Purchase, pk=pk)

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
            },
            status=status.HTTP_200_OK
        )


# -------------------------
# DELETE DRAFT PURCHASE ONLY
# -------------------------
class PurchaseDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "purchase"
    action_code = "delete"
    
    def delete(self, request, pk):
        purchase = get_object_or_404(Purchase, pk=pk)

        try:
            delete_purchase(purchase=purchase)
        except ValidationError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {"message": "Purchase deleted successfully"},
            status=status.HTTP_204_NO_CONTENT,
        )