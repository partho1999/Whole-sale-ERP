from django.shortcuts import get_object_or_404
from django.http import Http404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

# Import your original dynamic permission engine
from permissions.permissions import DynamicPermission

from .models import (
    Sale,
    SaleInvoice,
)

from .serializers import (
    SaleCreateSerializer,
    SaleSerializer,
    SaleInvoiceSerializer,
    SaleInvoiceDetailSerializer,
)

from .services import (
    create_sale,
    confirm_sale,
    update_sale,
    delete_sale,
)

# ==========================================
# 1. SALE CORE VIEWS
# ==========================================

class SaleListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "sale"
    action_code = "view"

    def get(self, request):
        sales = Sale.objects.all().order_by("-id")
        return Response(SaleSerializer(sales, many=True).data, status=status.HTTP_200_OK)


class SaleCreateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "sale"
    action_code = "create"

    def post(self, request):
        serializer = SaleCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        sale = create_sale(
            **serializer.validated_data,
            user=request.user
        )
        return Response(SaleSerializer(sale).data, status=status.HTTP_201_CREATED)


class SaleRetrieveAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "sale"
    action_code = "view"

    def get(self, request, pk):
        sale = get_object_or_404(Sale, pk=pk)
        return Response(SaleSerializer(sale).data, status=status.HTTP_200_OK)


class SaleUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "sale"
    action_code = "update"

    def put(self, request, pk):
        sale = get_object_or_404(Sale, pk=pk)

        serializer = SaleCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        sale = update_sale(
            sale=sale,
            **serializer.validated_data,
            user=request.user
        )
        return Response(SaleSerializer(sale).data, status=status.HTTP_200_OK)


class SaleConfirmAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "sale"
    action_code = "confirm"  # Explicit operational state action

    def post(self, request, pk):
        sale = get_object_or_404(Sale, pk=pk)
        sale = confirm_sale(
            sale=sale,
            user=request.user
        )
        return Response({
            "message": "Sale confirmed successfully",
            "sale_id": sale.id
        }, status=status.HTTP_200_OK)


class SaleDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "sale"
    action_code = "delete"

    def delete(self, request, pk):
        sale = get_object_or_404(Sale, pk=pk)
        delete_sale(sale=sale)
        return Response({"message": "Sale deleted successfully"}, status=status.HTTP_200_OK)


# ==========================================
# 2. SALE INVOICE VIEWS
# ==========================================

class SaleInvoiceListAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "invoice"
    action_code = "view"

    def get(self, request):
        invoices = (
            SaleInvoice.objects
            .select_related("sale", "sale__customer")
            .order_by("-id")
        )
        serializer = SaleInvoiceSerializer(invoices, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

class SaleInvoiceDetailAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "invoice"
    action_code = "view"

    def get(self, request, pk):
        """
        Fetches a single SaleInvoice by its database primary key ID.
        """
        invoice = get_object_or_404(
            SaleInvoice.objects.select_related("sale", "sale__customer"),
            pk=pk,  # Matches the ID parameter passed via the URL
        )
        serializer = SaleInvoiceDetailSerializer(invoice)
        return Response(serializer.data, status=status.HTTP_200_OK)


class SaleInvoiceBySaleAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "invoice"
    action_code = "view"

    def get(self, request, sale_id):
        invoice = get_object_or_404(
            SaleInvoice.objects.select_related("sale", "sale__customer"),
            sale_id=sale_id,
        )
        serializer = SaleInvoiceDetailSerializer(invoice)
        return Response(serializer.data, status=status.HTTP_200_OK)


class SaleInvoiceByCodeAPIView(APIView):
    permission_classes = [IsAuthenticated, DynamicPermission]
    module_code = "invoice"
    action_code = "view"

    def get(self, request):
        # 1. Pull sale_no safely from the URL query params dictionary
        sale_no = request.query_params.get("sale_no", None)
        
        if not sale_no:
            return Response(
                {"error": "Query parameter 'sale_no' is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 2. Fetch object with matching nested relationship filter
        invoice = get_object_or_404(
            SaleInvoice.objects.select_related("sale", "sale__customer"),
            sale__sale_no=sale_no,
        )

        serializer = SaleInvoiceDetailSerializer(invoice)
        return Response(serializer.data, status=status.HTTP_200_OK)