from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import (
    Customer,
    CustomerLedger,
)
from .serializers import (
    CustomerSerializer,
    CustomerLedgerSerializer,
)

class CustomerListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = Customer.objects.all()
        serializer = CustomerSerializer(
            queryset,
            many=True,
        )
        return Response(serializer.data)

    def post(self, request):
        serializer = CustomerSerializer(
            data=request.data
        )
        serializer.is_valid(
            raise_exception=True
        )
        # Saves and triggers our auto-generating code method smoothly
        serializer.save() 
        
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
        )
    
class CustomerDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        # Safely fetch the customer or return a clean 404 response
        return get_object_or_404(Customer, pk=pk)

    def get(self, request, pk):
        customer = self.get_object(pk)
        serializer = CustomerSerializer(customer)
        return Response(serializer.data)

    def put(self, request, pk):
        customer = self.get_object(pk)
        serializer = CustomerSerializer(
            customer,
            data=request.data,
        )
        serializer.is_valid(
            raise_exception=True
        )
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        customer = self.get_object(pk)
        customer.delete()
        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
    
class CustomerLedgerAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = CustomerLedger.objects.select_related(
            "customer"
        )
        
        # Pull query parameter from URL (e.g., /customer-ledgers/?customer=3)
        customer_id = request.query_params.get(
            "customer"
        )

        if customer_id:
            queryset = queryset.filter(
                customer_id=customer_id
            )

        serializer = CustomerLedgerSerializer(
            queryset,
            many=True,
        )
        return Response(serializer.data)