from django.shortcuts import get_object_or_404
from django.http import Http404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

# Import your original dynamic permission engine
from permissions.permissions import DynamicPermission

from .models import (
    Customer,
    CustomerLedger,
)
from .serializers import (
    CustomerSerializer,
    CustomerLedgerSerializer,
)

# ==========================================
# 1. CUSTOMER VIEWS
# ==========================================

class CustomerListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "customer"
    action_code = "view"

    def get(self, request):
        queryset = Customer.objects.all()
        serializer = CustomerSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CustomerCreateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "customer"
    action_code = "create"

    def post(self, request):
        serializer = CustomerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save() 
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CustomerDetailAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "customer"
    action_code = "view"

    def _get_object(self, pk):
        try:
            return Customer.objects.get(pk=pk)
        except Customer.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        customer = self._get_object(pk)
        serializer = CustomerSerializer(customer)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CustomerUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "customer"
    action_code = "update"

    def _get_object(self, pk):
        try:
            return Customer.objects.get(pk=pk)
        except Customer.DoesNotExist:
            raise Http404

    def put(self, request, pk):
        customer = self._get_object(pk)
        serializer = CustomerSerializer(customer, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)


class CustomerDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "customer"
    action_code = "delete"

    def _get_object(self, pk):
        try:
            return Customer.objects.get(pk=pk)
        except Customer.DoesNotExist:
            raise Http404

    def delete(self, request, pk):
        customer = self._get_object(pk)
        customer.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ==========================================
# 2. CUSTOMER LEDGER VIEWS
# ==========================================

class CustomerLedgerListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "customer_ledger"
    action_code = "view"

    def get(self, request):
        queryset = CustomerLedger.objects.select_related("customer")
        
        customer_id = request.query_params.get("customer")
        if customer_id:
            queryset = queryset.filter(customer_id=customer_id)

        serializer = CustomerLedgerSerializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)