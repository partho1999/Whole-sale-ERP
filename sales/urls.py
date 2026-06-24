from django.urls import path
from .views import (
    SaleListAPIView, SaleCreateAPIView, SaleRetrieveAPIView, 
    SaleUpdateAPIView, SaleConfirmAPIView, SaleDeleteAPIView,
    SaleInvoiceListAPIView,SaleInvoiceDetailAPIView, SaleInvoiceBySaleAPIView, SaleInvoiceByCodeAPIView
)

urlpatterns = [
    # Sales Core
    path("", SaleListAPIView.as_view(), name="sale-list"),
    path("create/", SaleCreateAPIView.as_view(), name="sale-create"),
    path("<int:pk>/", SaleRetrieveAPIView.as_view(), name="sale-detail"),
    path("<int:pk>/update/", SaleUpdateAPIView.as_view(), name="sale-update"),
    path("<int:pk>/confirm/", SaleConfirmAPIView.as_view(), name="sale-confirm"),
    path("<int:pk>/delete/", SaleDeleteAPIView.as_view(), name="sale-delete"),

    # Sale Invoices
    path("invoices/", SaleInvoiceListAPIView.as_view(), name="invoice-list"),
    path("invoices/<int:pk>/", SaleInvoiceDetailAPIView.as_view(), name="invoice-detail"),
    path("invoices/by-sale/<int:sale_id>/", SaleInvoiceBySaleAPIView.as_view(), name="invoice-by-sale"),
    path("invoices/by-code/", SaleInvoiceByCodeAPIView.as_view(), name="invoice-by-code"),
]