from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.shortcuts import get_object_or_404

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

class WarehouseListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        warehouses = Warehouse.objects.all()

        serializer = WarehouseSerializer(
            warehouses,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = WarehouseSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
    
class WarehouseDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        return Warehouse.objects.get(pk=pk)

    def get(self, request, pk):
        warehouse = self.get_object(pk)

        serializer = WarehouseSerializer(
            warehouse
        )

        return Response(serializer.data)

    def put(self, request, pk):
        warehouse = self.get_object(pk)

        serializer = WarehouseSerializer(
            warehouse,
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        serializer.save()

        return Response(serializer.data)

    def delete(self, request, pk):
        warehouse = self.get_object(pk)

        warehouse.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
    
class StockListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        stocks = Stock.objects.select_related(
            "warehouse",
            "variant"
        )

        serializer = StockSerializer(
            stocks,
            many=True
        )

        return Response(serializer.data)
    
class StockDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        # Safely fetch the stock with optimized joins or return a clean 404
        stock = get_object_or_404(
            Stock.objects.select_related("warehouse", "variant"), 
            pk=pk
        )

        serializer = StockSerializer(stock)
        return Response(serializer.data)
    
class StockTransactionListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        queryset = StockTransaction.objects.select_related(
            "warehouse",
            "variant",
            "created_by",
        ).order_by("-created_at")

        serializer = StockTransactionSerializer(
            queryset,
            many=True
        )

        return Response(serializer.data)
    
class StockTransactionDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        # Safely fetch the transaction with select_related optimization, 
        # or return a clean 404 response if not found.
        transaction = get_object_or_404(
            StockTransaction.objects.select_related(
                "warehouse",
                "variant",
                "created_by"
            ),
            pk=pk
        )

        serializer = StockTransactionSerializer(transaction)
        return Response(serializer.data)