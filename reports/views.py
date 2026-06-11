from datetime import date

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import (
    IsAuthenticated,
)

from inventory.models import (
    Stock,
    StockTransaction,
)

from .serializers import (
    StockReportSerializer,
    StockLedgerSerializer,
    CustomerDueSerializer,
    SupplierDueSerializer,
    CustomerLedgerSerializer,
    SupplierLedgerSerializer,
)

from django.shortcuts import (
    get_object_or_404,
)

from customers.models import (
    Customer,
    CustomerLedger,
)

from suppliers.models import (
    Supplier,
    SupplierLedger,
)

from purchases.models import (
    Purchase,
    PurchaseItem,
)

from sales.models import (
    Sale,
    SaleItem,
)

from products.models import (
    ProductVariant,
)

from django.db.models import (
    Sum,
    Count,
    Avg,
    F,
)

LOW_STOCK_LIMIT = 10

#####################################
# Daily Sales Report 
#####################################
class DailySalesReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        today = date.today()

        queryset = (
            Sale.objects.filter(
                status="confirmed",
                sale_date=today,
            )
        )

        data = queryset.aggregate(
            total_sales=Sum("total"),
            total_discount=Sum("discount"),
            total_due=Sum("due_amount"),
            total_paid=Sum("paid_amount"),
            sales_count=Count("id"),
        )

        return Response(data)
    
#####################################
# Monthly Sales Report
#####################################
class MonthlySalesReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        today = date.today()

        queryset = (
            Sale.objects.filter(
                status="confirmed",
                sale_date__year=today.year,
                sale_date__month=today.month,
            )
        )

        data = queryset.aggregate(
            total_sales=Sum("total"),
            total_discount=Sum("discount"),
            total_due=Sum("due_amount"),
            total_paid=Sum("paid_amount"),
            sales_count=Count("id"),
        )

        return Response(data)
    
#####################################
# Yearly Sales Report 
#####################################
class YearlySalesReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        today = date.today()

        queryset = (
            Sale.objects.filter(
                status="confirmed",
                sale_date__year=today.year,
            )
        )

        data = queryset.aggregate(
            total_sales=Sum("total"),
            total_discount=Sum("discount"),
            total_due=Sum("due_amount"),
            total_paid=Sum("paid_amount"),
            sales_count=Count("id"),
        )

        return Response(data)

#####################################
# Sales Custom Range Report
#####################################    
class SalesRangeReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        start_date = request.query_params.get(
            "start_date"
        )

        end_date = request.query_params.get(
            "end_date"
        )

        if not start_date or not end_date:
            return Response(
                {
                    "error":
                    "start_date and end_date are required"
                },
                status=400,
            )

        queryset = (
            Sale.objects.filter(
                status="confirmed",
                sale_date__range=[
                    start_date,
                    end_date,
                ],
            )
        )

        data = queryset.aggregate(
            total_sales=Sum("total"),
            total_discount=Sum("discount"),
            total_due=Sum("due_amount"),
            total_paid=Sum("paid_amount"),
            sales_count=Count("id"),
        )

        data["start_date"] = start_date
        data["end_date"] = end_date

        return Response(data)
    
#####################################
# Daily Purchase Report
#####################################    
class DailyPurchaseReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        today = date.today()

        queryset = (
            Purchase.objects.filter(
                status="confirmed",
                purchase_date=today,
            )
        )

        data = queryset.aggregate(
            total_purchase=Sum("total"),
            total_discount=Sum("discount"),
            total_due=Sum("due_amount"),
            purchase_count=Count("id"),
        )

        return Response(data)

#####################################
# Monthly Purchase Report
#####################################   
class MonthlyPurchaseReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        today = date.today()

        queryset = (
            Purchase.objects.filter(
                status="confirmed",
                purchase_date__year=today.year,
                purchase_date__month=today.month,
            )
        )

        data = queryset.aggregate(
            total_purchase=Sum("total"),
            total_discount=Sum("discount"),
            total_due=Sum("due_amount"),
            purchase_count=Count("id"),
        )

        return Response(data)

#####################################
# Yearly Purchase Report
#####################################    
class YearlyPurchaseReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        today = date.today()

        queryset = (
            Purchase.objects.filter(
                status="confirmed",
                purchase_date__year=today.year,
            )
        )

        data = queryset.aggregate(
            total_purchase=Sum("total"),
            total_discount=Sum("discount"),
            total_due=Sum("due_amount"),
            purchase_count=Count("id"),
        )

        return Response(data)

#####################################
# Purchase Custom Range Report
#####################################   
class PurchaseRangeReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        start_date = request.query_params.get(
            "start_date"
        )

        end_date = request.query_params.get(
            "end_date"
        )

        if not start_date or not end_date:
            return Response(
                {
                    "error":
                    "start_date and end_date are required"
                },
                status=400,
            )

        queryset = (
            Purchase.objects.filter(
                status="confirmed",
                purchase_date__range=[
                    start_date,
                    end_date,
                ],
            )
        )

        data = queryset.aggregate(
            total_purchase=Sum("total"),
            total_discount=Sum("discount"),
            total_due=Sum("due_amount"),
            purchase_count=Count("id"),
        )

        data["start_date"] = start_date
        data["end_date"] = end_date

        return Response(data)
  
#####################################
# Current Stock Report
#####################################       
class CurrentStockReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        stocks = (
            Stock.objects
            .select_related(
                "variant",
                "warehouse",
            )
            .order_by(
                "variant_id"
            )
        )

        serializer = (
            StockReportSerializer(
                stocks,
                many=True,
            )
        )

        return Response(
            serializer.data
        )

#####################################
# Low Stock Report
##################################### 
class LowStockReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        stocks = (
            Stock.objects
            .filter(
                quantity__lte=10,
                quantity__gt=0,
            )
            .select_related(
                "variant",
                "warehouse",
            )
        )

        serializer = (
            StockReportSerializer(
                stocks,
                many=True,
            )
        )

        return Response(
            serializer.data
        )
    
#####################################
# Out of Stock Report
#####################################
class OutOfStockReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        stocks = (
            Stock.objects
            .filter(
                quantity=0
            )
            .select_related(
                "variant",
                "warehouse",
            )
        )

        serializer = (
            StockReportSerializer(
                stocks,
                many=True,
            )
        )

        return Response(
            serializer.data
        )
#####################################
# Customer Due List
#####################################
class CustomerDueReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        customers = (
            Customer.objects
            .filter(
                current_balance__gt=0
            )
            .order_by(
                "-current_balance"
            )
        )

        serializer = (
            CustomerDueSerializer(
                customers,
                many=True,
            )
        )

        return Response(
            serializer.data
        )  
    
#####################################
# Customer Due Detail
#####################################
class CustomerDueDetailAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
        pk,
    ):

        customer = get_object_or_404(
            Customer,
            pk=pk,
        )

        serializer = (
            CustomerDueSerializer(
                customer
            )
        )

        return Response(
            serializer.data
        )
    
#####################################
# Supplier Due List
#####################################
class SupplierDueReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        suppliers = (
            Supplier.objects
            .filter(
                current_balance__gt=0
            )
            .order_by(
                "-current_balance"
            )
        )

        serializer = (
            SupplierDueSerializer(
                suppliers,
                many=True,
            )
        )

        return Response(
            serializer.data
        )

#####################################
# Supplier Due Detail
#####################################
class SupplierDueDetailAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
        pk,
    ):

        supplier = get_object_or_404(
            Supplier,
            pk=pk,
        )

        serializer = (
            SupplierDueSerializer(
                supplier
            )
        )

        return Response(
            serializer.data
        )
    
#####################################
#  Due Summary
#####################################
class DueSummaryAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        customer_due = (
            Customer.objects.aggregate(
                total=Sum(
                    "current_balance"
                )
            )["total"]
            or 0
        )

        supplier_due = (
            Supplier.objects.aggregate(
                total=Sum(
                    "current_balance"
                )
            )["total"]
            or 0
        )

        return Response(
            {
                "total_customer_due":
                    customer_due,

                "total_supplier_due":
                    supplier_due,
            }
        )

#####################################
#  Customer Ledger Report
#####################################    
class CustomerLedgerReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
        customer_id,
    ):

        get_object_or_404(
            Customer,
            pk=customer_id,
        )

        ledgers = (
            CustomerLedger.objects
            .filter(
                customer_id=customer_id
            )
            .order_by(
                "created_at"
            )
        )

        start_date = request.query_params.get(
            "start_date"
        )

        end_date = request.query_params.get(
            "end_date"
        )

        if start_date:
            ledgers = (
                ledgers.filter(
                    created_at__date__gte=start_date
                )
            )

        if end_date:
            ledgers = (
                ledgers.filter(
                    created_at__date__lte=end_date
                )
            )

        serializer = (
            CustomerLedgerSerializer(
                ledgers,
                many=True,
            )
        )

        return Response(
            serializer.data
        )

#####################################
#  Supplier Ledger Report
#####################################     
class SupplierLedgerReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
        supplier_id,
    ):

        get_object_or_404(
            Supplier,
            pk=supplier_id,
        )

        ledgers = (
            SupplierLedger.objects
            .filter(
                supplier_id=supplier_id
            )
            .order_by(
                "created_at"
            )
        )

        start_date = request.query_params.get(
            "start_date"
        )

        end_date = request.query_params.get(
            "end_date"
        )

        if start_date:
            ledgers = (
                ledgers.filter(
                    created_at__date__gte=start_date
                )
            )

        if end_date:
            ledgers = (
                ledgers.filter(
                    created_at__date__lte=end_date
                )
            )

        serializer = (
            SupplierLedgerSerializer(
                ledgers,
                many=True,
            )
        )

        return Response(
            serializer.data
        )
    
#####################################
#  Stock Ledger Report
##################################### 
class StockLedgerReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        transactions = (
            StockTransaction.objects
            .select_related(
                "warehouse",
                "variant",
            )
            .order_by(
                "-created_at"
            )
        )

        warehouse = request.query_params.get(
            "warehouse"
        )

        variant = request.query_params.get(
            "variant"
        )

        start_date = request.query_params.get(
            "start_date"
        )

        end_date = request.query_params.get(
            "end_date"
        )

        if warehouse:
            transactions = (
                transactions.filter(
                    warehouse_id=warehouse
                )
            )

        if variant:
            transactions = (
                transactions.filter(
                    variant_id=variant
                )
            )

        if start_date:
            transactions = (
                transactions.filter(
                    created_at__date__gte=start_date
                )
            )

        if end_date:
            transactions = (
                transactions.filter(
                    created_at__date__lte=end_date
                )
            )

        serializer = (
            StockLedgerSerializer(
                transactions,
                many=True,
            )
        )

        return Response(
            serializer.data
        )
    
#####################################
#  Customer Ledger Summary
#####################################
class CustomerLedgerSummaryAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
        customer_id,
    ):

        customer = get_object_or_404(
            Customer,
            pk=customer_id,
        )

        debit = (
            CustomerLedger.objects
            .filter(
                customer=customer
            )
            .aggregate(
                total=Sum("debit")
            )["total"]
            or 0
        )

        credit = (
            CustomerLedger.objects
            .filter(
                customer=customer
            )
            .aggregate(
                total=Sum("credit")
            )["total"]
            or 0
        )

        return Response(
            {
                "customer":
                    customer.name,

                "total_debit":
                    debit,

                "total_credit":
                    credit,

                "balance":
                    customer.current_balance,
            }
        )

#####################################
#  Supplier Ledger Summary
#####################################    
class SupplierLedgerSummaryAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
        supplier_id,
    ):

        supplier = get_object_or_404(
            Supplier,
            pk=supplier_id,
        )

        debit = (
            SupplierLedger.objects
            .filter(
                supplier=supplier
            )
            .aggregate(
                total=Sum("debit")
            )["total"]
            or 0
        )

        credit = (
            SupplierLedger.objects
            .filter(
                supplier=supplier
            )
            .aggregate(
                total=Sum("credit")
            )["total"]
            or 0
        )

        return Response(
            {
                "supplier":
                    supplier.name,

                "total_debit":
                    debit,

                "total_credit":
                    credit,

                "balance":
                    supplier.current_balance,
            }
        )
    
#####################################
# Dashboard Report
#####################################
class DashboardReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        today = date.today()

        today_sales = (
            Sale.objects.filter(
                status="confirmed",
                sale_date=today,
            ).aggregate(
                total=Sum("total")
            )["total"]
            or 0
        )

        today_purchase = (
            Purchase.objects.filter(
                status="confirmed",
                purchase_date=today,
            ).aggregate(
                total=Sum("total")
            )["total"]
            or 0
        )

        month_sales = (
            Sale.objects.filter(
                status="confirmed",
                sale_date__year=today.year,
                sale_date__month=today.month,
            ).aggregate(
                total=Sum("total")
            )["total"]
            or 0
        )

        month_purchase = (
            Purchase.objects.filter(
                status="confirmed",
                purchase_date__year=today.year,
                purchase_date__month=today.month,
            ).aggregate(
                total=Sum("total")
            )["total"]
            or 0
        )

        customer_due = (
            Customer.objects.aggregate(
                total=Sum(
                    "current_balance"
                )
            )["total"]
            or 0
        )

        supplier_due = (
            Supplier.objects.aggregate(
                total=Sum(
                    "current_balance"
                )
            )["total"]
            or 0
        )

        stock_qty = (
            Stock.objects.aggregate(
                total=Sum("quantity")
            )["total"]
            or 0
        )

        return Response(
            {
                "sales": {
                    "today": today_sales,
                    "this_month": month_sales,
                },
                "purchases": {
                    "today": today_purchase,
                    "this_month": month_purchase,
                },
                "dues": {
                    "customer_due": customer_due,
                    "supplier_due": supplier_due,
                },
                "inventory": {
                    "stock_qty": stock_qty,
                },
                "counts": {
                    "customers": Customer.objects.count(),
                    "suppliers": Supplier.objects.count(),
                    "sales": Sale.objects.count(),
                    "purchases": Purchase.objects.count(),
                }
            }
        )
    
#####################################
# Top Selling Products
#####################################
class TopSellingProductsAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        start_date = request.query_params.get(
            "start_date"
        )

        end_date = request.query_params.get(
            "end_date"
        )

        queryset = (
            SaleItem.objects
            .filter(
                sale__status="confirmed"
            )
        )

        if start_date:
            queryset = queryset.filter(
                sale__sale_date__gte=start_date
            )

        if end_date:
            queryset = queryset.filter(
                sale__sale_date__lte=end_date
            )

        data = (
            queryset
            .values(
                "variant_id",
                "variant__variant_sku",
                "variant__product__name",
                "variant__size",
                "variant__color",
            )
            .annotate(
                sold_qty=Sum(
                    "quantity"
                ),
                sales_amount=Sum(
                    "total_price"
                ),
            )
            .order_by(
                "-sold_qty"
            )
        )

        return Response(data)
    
#####################################
# Profit Report
#####################################
class ProfitReportAPIView(
    APIView
):
    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        start_date = request.query_params.get(
            "start_date"
        )

        end_date = request.query_params.get(
            "end_date"
        )

        sales_queryset = (
            SaleItem.objects.filter(
                sale__status="confirmed"
            )
        )

        if start_date:
            sales_queryset = sales_queryset.filter(
                sale__sale_date__gte=start_date
            )

        if end_date:
            sales_queryset = sales_queryset.filter(
                sale__sale_date__lte=end_date
            )

        revenue = (
            sales_queryset.aggregate(
                total=Sum(
                    "total_price"
                )
            )["total"]
            or 0
        )

        estimated_cost = 0

        for item in sales_queryset:

            avg_cost = (
                PurchaseItem.objects
                .filter(
                    variant=item.variant
                )
                .aggregate(
                    avg=Avg(
                        "unit_cost"
                    )
                )["avg"]
                or 0
            )

            estimated_cost += (
                avg_cost
                * item.quantity
            )

        gross_profit = (
            revenue
            - estimated_cost
        )

        margin = 0

        if revenue > 0:
            margin = round(
                (
                    gross_profit
                    / revenue
                ) * 100,
                2
            )

        return Response(
            {
                "revenue": revenue,
                "estimated_cost": estimated_cost,
                "gross_profit": gross_profit,
                "profit_margin_percent": margin,
            }
        )