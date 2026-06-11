from django.urls import path

from .views import (
    DailySalesReportAPIView,
    MonthlySalesReportAPIView,
    YearlySalesReportAPIView,

    DailyPurchaseReportAPIView,
    MonthlyPurchaseReportAPIView,
    YearlyPurchaseReportAPIView,

    SalesRangeReportAPIView,
    PurchaseRangeReportAPIView,

    CurrentStockReportAPIView,
    LowStockReportAPIView,
    OutOfStockReportAPIView,
    StockLedgerReportAPIView,
    CustomerDueReportAPIView,
    CustomerDueDetailAPIView,
    SupplierDueReportAPIView,
    SupplierDueDetailAPIView,
    DueSummaryAPIView,
    CustomerLedgerReportAPIView,
    SupplierLedgerReportAPIView,
    
    CustomerLedgerSummaryAPIView,
    SupplierLedgerSummaryAPIView,

    DashboardReportAPIView,
    TopSellingProductsAPIView,
    ProfitReportAPIView,
)

urlpatterns = [

    # SALES

    path(
        "sales/daily/",
        DailySalesReportAPIView.as_view(),
    ),

    path(
        "sales/monthly/",
        MonthlySalesReportAPIView.as_view(),
    ),

    path(
        "sales/yearly/",
        YearlySalesReportAPIView.as_view(),
    ),

    # PURCHASES

    path(
        "purchases/daily/",
        DailyPurchaseReportAPIView.as_view(),
    ),

    path(
        "purchases/monthly/",
        MonthlyPurchaseReportAPIView.as_view(),
    ),

    path(
        "purchases/yearly/",
        YearlyPurchaseReportAPIView.as_view(),
    ),

    #custom sales/purchase

    path(
        "sales/range/",
        SalesRangeReportAPIView.as_view(),
    ),

    path(
        "purchases/range/",
        PurchaseRangeReportAPIView.as_view(),
    ),

    #Stock Reports

    path(
        "stock/current/",
        CurrentStockReportAPIView.as_view(),
    ),

    path(
        "stock/low/",
        LowStockReportAPIView.as_view(),
    ),

    path(
        "stock/out/",
        OutOfStockReportAPIView.as_view(),
    ),

    # path(
    #     "stock/ledger/",
    #     StockLedgerReportAPIView.as_view(),
    # ),

    #Due Reports
    
    path(
        "customer-dues/",
        CustomerDueReportAPIView.as_view(),
    ),

    path(
        "customer-dues/<int:pk>/",
        CustomerDueDetailAPIView.as_view(),
    ),

    path(
        "supplier-dues/",
        SupplierDueReportAPIView.as_view(),
    ),

    path(
        "supplier-dues/<int:pk>/",
        SupplierDueDetailAPIView.as_view(),
    ),

    path(
        "due-summary/",
        DueSummaryAPIView.as_view(),
    ),  

    #Ledger Reports

    path(
        "customer-ledger/<int:customer_id>/",
        CustomerLedgerReportAPIView.as_view(),
    ),

    path(
        "customer-ledger-summary/<int:customer_id>/",
        CustomerLedgerSummaryAPIView.as_view(),
    ),

    path(
        "supplier-ledger/<int:supplier_id>/",
        SupplierLedgerReportAPIView.as_view(),
    ),

    path(
        "supplier-ledger-summary/<int:supplier_id>/",
        SupplierLedgerSummaryAPIView.as_view(),
    ),

    path(
        "stock/ledger/",
        StockLedgerReportAPIView.as_view(),
    ),

    path(
        "dashboard/",
        DashboardReportAPIView.as_view(),
    ),

    path(
        "top-selling-products/",
        TopSellingProductsAPIView.as_view(),
    ),

    path(
        "profit/",
        ProfitReportAPIView.as_view(),
    ),
]