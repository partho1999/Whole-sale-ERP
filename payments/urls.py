from django.urls import path

from .views import (
    CustomerPaymentCreateAPIView,
    CustomerPaymentListAPIView,
    CustomerPaymentRetrieveAPIView,

    SupplierPaymentCreateAPIView,
    SupplierPaymentListAPIView,
    SupplierPaymentRetrieveAPIView,
)

urlpatterns = [

    # CUSTOMER PAYMENTS

    path(
        "customers/",
        CustomerPaymentCreateAPIView.as_view(),
        name="customer-payment-create",
    ),

    path(
        "customers/list/",
        CustomerPaymentListAPIView.as_view(),
        name="customer-payment-list",
    ),

    path(
        "customers/<int:pk>/",
        CustomerPaymentRetrieveAPIView.as_view(),
        name="customer-payment-detail",
    ),

    # SUPPLIER PAYMENTS

    path(
        "suppliers/",
        SupplierPaymentCreateAPIView.as_view(),
        name="supplier-payment-create",
    ),

    path(
        "suppliers/list/",
        SupplierPaymentListAPIView.as_view(),
        name="supplier-payment-list",
    ),

    path(
        "suppliers/<int:pk>/",
        SupplierPaymentRetrieveAPIView.as_view(),
        name="supplier-payment-detail",
    ),
]