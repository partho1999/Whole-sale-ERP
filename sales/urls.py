from django.urls import path

from .views import (
    SaleCreateAPIView,
    SaleListAPIView,
    SaleRetrieveAPIView,
    SaleConfirmAPIView,
    SaleUpdateAPIView,
    SaleDeleteAPIView,
    SaleInvoiceListAPIView,
    SaleInvoiceBySaleAPIView,
    SaleInvoiceByCodeAPIView,
)

urlpatterns = [
    path("", SaleCreateAPIView.as_view()),
    path("list/", SaleListAPIView.as_view()),
    path("<int:pk>/", SaleRetrieveAPIView.as_view()),
    path("<int:pk>/update/", SaleUpdateAPIView.as_view()),
    path("<int:pk>/confirm/", SaleConfirmAPIView.as_view()),
    path("<int:pk>/delete/", SaleDeleteAPIView.as_view()),
    path("invoices/", SaleInvoiceListAPIView.as_view()),
    path("invoices/sale-id/<int:sale_id>/", SaleInvoiceBySaleAPIView.as_view()),
    path("invoices/sale-code/<str:sale_no>/", SaleInvoiceByCodeAPIView.as_view()),
]