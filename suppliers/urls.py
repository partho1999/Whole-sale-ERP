from django.urls import path

from .views import (
    SupplierListCreateAPIView,
    SupplierDetailAPIView,
    SupplierLedgerAPIView,
)

urlpatterns = [

    path(
        "",
        SupplierListCreateAPIView.as_view(),
    ),

    path(
        "<int:pk>/",
        SupplierDetailAPIView.as_view(),
    ),

    path(
        "ledgers/",
        SupplierLedgerAPIView.as_view(),
    ),
]