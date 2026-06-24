from django.urls import path

from .views import (
    # Supplier Views
    SupplierListAPIView,
    SupplierCreateAPIView,
    SupplierDetailAPIView,
    SupplierUpdateAPIView,
    SupplierDeleteAPIView,

    # Supplier Ledger Views
    SupplierLedgerListAPIView,
)

urlpatterns = [

    # =====================================
    # SUPPLIERS
    # =====================================

    path(
        "",
        SupplierListAPIView.as_view(),
        name="supplier-list",
    ),

    path(
        "create/",
        SupplierCreateAPIView.as_view(),
        name="supplier-create",
    ),

    path(
        "<int:pk>/",
        SupplierDetailAPIView.as_view(),
        name="supplier-detail",
    ),

    path(
        "<int:pk>/update/",
        SupplierUpdateAPIView.as_view(),
        name="supplier-update",
    ),

    path(
        "<int:pk>/delete/",
        SupplierDeleteAPIView.as_view(),
        name="supplier-delete",
    ),

    # =====================================
    # SUPPLIER LEDGERS
    # =====================================

    path(
        "ledgers/",
        SupplierLedgerListAPIView.as_view(),
        name="supplier-ledger-list",
    ),
]