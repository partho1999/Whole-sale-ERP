from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import (
    Supplier,
    SupplierLedger,
)
from .serializers import (
    SupplierSerializer,
    SupplierLedgerSerializer,
)

class SupplierListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        suppliers = Supplier.objects.all()
        serializer = SupplierSerializer(
            suppliers,
            many=True
        )
        return Response(serializer.data)

    def post(self, request):
        serializer = SupplierSerializer(
            data=request.data
        )
        serializer.is_valid(
            raise_exception=True
        )
        # Triggers our custom save logic seamlessly
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
    
class SupplierDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        # Safely fetch the supplier or cleanly return a 404 response
        return get_object_or_404(Supplier, pk=pk)

    def get(self, request, pk):
        supplier = self.get_object(pk)
        serializer = SupplierSerializer(supplier)
        return Response(serializer.data)

    def put(self, request, pk):
        supplier = self.get_object(pk)
        serializer = SupplierSerializer(
            supplier,
            data=request.data,
        )
        serializer.is_valid(
            raise_exception=True
        )
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        supplier = self.get_object(pk)
        supplier.delete()
        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
    
class SupplierLedgerAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = SupplierLedger.objects.select_related(
            "supplier"
        )

        # Swapped to DRF's native query_params handler
        supplier_id = request.query_params.get(
            "supplier"
        )

        if supplier_id:
            queryset = queryset.filter(
                supplier_id=supplier_id
            )

        serializer = SupplierLedgerSerializer(
            queryset,
            many=True
        )
        return Response(serializer.data)