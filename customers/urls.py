from django.urls import path

from .views import (
    # Customer Views
    CustomerListAPIView,
    CustomerCreateAPIView,
    CustomerDetailAPIView,
    CustomerUpdateAPIView,
    CustomerDeleteAPIView,

    # Customer Ledger Views
    CustomerLedgerListAPIView,
)

urlpatterns = [

    # =====================================
    # CUSTOMERS
    # =====================================

    path(
        "",
        CustomerListAPIView.as_view(),
        name="customer-list",
    ),

    path(
        "create/",
        CustomerCreateAPIView.as_view(),
        name="customer-create",
    ),

    path(
        "<int:pk>/",
        CustomerDetailAPIView.as_view(),
        name="customer-detail",
    ),

    path(
        "<int:pk>/update/",
        CustomerUpdateAPIView.as_view(),
        name="customer-update",
    ),

    path(
        "<int:pk>/delete/",
        CustomerDeleteAPIView.as_view(),
        name="customer-delete",
    ),

    # =====================================
    # CUSTOMER LEDGERS
    # =====================================

    path(
        "ledgers/",
        CustomerLedgerListAPIView.as_view(),
        name="customer-ledger-list",
    ),
]