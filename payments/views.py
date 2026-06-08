from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import (
    CustomerPayment,
    SupplierPayment,
)

from .serializers import (
    CustomerPaymentCreateSerializer,
    SupplierPaymentCreateSerializer,

    CustomerPaymentSerializer,
    SupplierPaymentSerializer,
)

from .services import (
    create_customer_payment,
    create_supplier_payment,
)


# ==========================================
# CUSTOMER PAYMENT
# ==========================================

class CustomerPaymentCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = CustomerPaymentCreateSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        payment = create_customer_payment(
            **serializer.validated_data,
            user=request.user,
        )

        return Response(
            CustomerPaymentSerializer(
                payment
            ).data,
            status=status.HTTP_201_CREATED,
        )


class CustomerPaymentListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        payments = (
            CustomerPayment.objects
            .select_related("customer")
            .order_by("-id")
        )

        serializer = CustomerPaymentSerializer(
            payments,
            many=True,
        )

        return Response(
            serializer.data
        )


class CustomerPaymentRetrieveAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        payment = get_object_or_404(
            CustomerPayment.objects.select_related(
                "customer"
            ),
            pk=pk,
        )

        serializer = CustomerPaymentSerializer(
            payment
        )

        return Response(
            serializer.data
        )


# ==========================================
# SUPPLIER PAYMENT
# ==========================================

class SupplierPaymentCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = SupplierPaymentCreateSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        payment = create_supplier_payment(
            **serializer.validated_data,
            user=request.user,
        )

        return Response(
            SupplierPaymentSerializer(
                payment
            ).data,
            status=status.HTTP_201_CREATED,
        )


class SupplierPaymentListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        payments = (
            SupplierPayment.objects
            .select_related("supplier")
            .order_by("-id")
        )

        serializer = SupplierPaymentSerializer(
            payments,
            many=True,
        )

        return Response(
            serializer.data
        )


class SupplierPaymentRetrieveAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        payment = get_object_or_404(
            SupplierPayment.objects.select_related(
                "supplier"
            ),
            pk=pk,
        )

        serializer = SupplierPaymentSerializer(
            payment
        )

        return Response(
            serializer.data
        )