from django.urls import path

from .views import (
    CustomerListCreateAPIView,
    CustomerDetailAPIView,
    CustomerLedgerAPIView,
)

urlpatterns = [

    path(
        "",
        CustomerListCreateAPIView.as_view(),
        name="customer-list",
    ),

    path(
        "<int:pk>/",
        CustomerDetailAPIView.as_view(),
        name="customer-detail",
    ),

    path(
        "ledgers/",
        CustomerLedgerAPIView.as_view(),
        name="customer-ledger",
    ),
]