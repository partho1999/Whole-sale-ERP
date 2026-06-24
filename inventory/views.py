from django.shortcuts import get_object_or_404
from django.http import Http404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

# Import your original dynamic permission engine
from permissions.permissions import DynamicPermission

from .models import (
    Warehouse,
    Stock,
    StockTransaction,
)

from .serializers import (
    WarehouseSerializer,
    StockSerializer,
    StockTransactionSerializer,
)

# ==========================================
# 1. WAREHOUSE VIEWS
# ==========================================

class WarehouseListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "warehouse"
    action_code = "view"

    def get(self, request):
        warehouses = Warehouse.objects.all()
        serializer = WarehouseSerializer(warehouses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class WarehouseCreateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "warehouse"
    action_code = "create"

    def post(self, request):
        serializer = WarehouseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class WarehouseDetailAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "warehouse"
    action_code = "view"

    def _get_object(self, pk):
        try:
            return Warehouse.objects.get(pk=pk)
        except Warehouse.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        warehouse = self._get_object(pk)
        serializer = WarehouseSerializer(warehouse)
        return Response(serializer.data, status=status.HTTP_200_OK)


class WarehouseUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "warehouse"
    action_code = "update"

    def _get_object(self, pk):
        try:
            return Warehouse.objects.get(pk=pk)
        except Warehouse.DoesNotExist:
            raise Http404

    def put(self, request, pk):
        warehouse = self._get_object(pk)
        serializer = WarehouseSerializer(warehouse, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)


class WarehouseDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "warehouse"
    action_code = "delete"

    def _get_object(self, pk):
        try:
            return Warehouse.objects.get(pk=pk)
        except Warehouse.DoesNotExist:
            raise Http404

    def delete(self, request, pk):
        warehouse = self._get_object(pk)
        warehouse.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ==========================================
# 2. STOCK VIEWS
# ==========================================

class StockListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "stock"
    action_code = "view"

    def get(self, request):
        stocks = Stock.objects.select_related("warehouse", "variant")
        serializer = StockSerializer(stocks, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class StockDetailAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "stock"
    action_code = "view"

    def get(self, request, pk):
        stock = get_object_or_404(
            Stock.objects.select_related("warehouse", "variant"), 
            pk=pk
        )
        serializer = StockSerializer(stock)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ==========================================
# 3. STOCK TRANSACTION VIEWS
# ==========================================

class StockTransactionListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "stock_transaction"
    action_code = "view"

    def get(self, request):
        queryset = StockTransaction.objects.select_related(
            "warehouse",
            "variant",
            "created_by",
        ).order_by("-created_at")

        serializer = StockTransactionSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class StockTransactionDetailAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "stock_transaction"
    action_code = "view"

    def get(self, request, pk):
        transaction = get_object_or_404(
            StockTransaction.objects.select_related(
                "warehouse",
                "variant",
                "created_by"
            ),
            pk=pk
        )
        serializer = StockTransactionSerializer(transaction)
        return Response(serializer.data, status=status.HTTP_200_OK)