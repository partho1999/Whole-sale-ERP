from django.shortcuts import get_object_or_404
from django.http import Http404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

# Import your original dynamic permission engine
from permissions.permissions import DynamicPermission

from .models import (
    Supplier,
    SupplierLedger,
)
from .serializers import (
    SupplierSerializer,
    SupplierLedgerSerializer,
)

# ==========================================
# 1. SUPPLIER VIEWS
# ==========================================

class SupplierListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "supplier"
    action_code = "view"

    def get(self, request):
        suppliers = Supplier.objects.all()
        serializer = SupplierSerializer(suppliers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class SupplierCreateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "supplier"
    action_code = "create"

    def post(self, request):
        serializer = SupplierSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class SupplierDetailAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "supplier"
    action_code = "view"

    def _get_object(self, pk):
        try:
            return Supplier.objects.get(pk=pk)
        except Supplier.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        supplier = self._get_object(pk)
        serializer = SupplierSerializer(supplier)
        return Response(serializer.data, status=status.HTTP_200_OK)


class SupplierUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "supplier"
    action_code = "update"

    def _get_object(self, pk):
        try:
            return Supplier.objects.get(pk=pk)
        except Supplier.DoesNotExist:
            raise Http404

    def put(self, request, pk):
        supplier = self._get_object(pk)
        serializer = SupplierSerializer(supplier, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)


class SupplierDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "supplier"
    action_code = "delete"

    def _get_object(self, pk):
        try:
            return Supplier.objects.get(pk=pk)
        except Supplier.DoesNotExist:
            raise Http404

    def delete(self, request, pk):
        supplier = self._get_object(pk)
        supplier.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ==========================================
# 2. SUPPLIER LEDGER VIEWS
# ==========================================

class SupplierLedgerListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "supplier_ledger"
    action_code = "view"

    def get(self, request):
        queryset = SupplierLedger.objects.select_related("supplier")

        supplier_id = request.query_params.get("supplier")
        if supplier_id:
            queryset = queryset.filter(supplier_id=supplier_id)

        serializer = SupplierLedgerSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)