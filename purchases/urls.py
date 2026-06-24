from django.urls import path
from .views import (
    PurchaseListAPIView,
    PurchaseCreateAPIView,
    PurchaseRetrieveAPIView,
    PurchaseUpdateAPIView,
    PurchaseConfirmAPIView,
    PurchaseDeleteAPIView,
)

urlpatterns = [
    path("", PurchaseListAPIView.as_view(), name="purchase-list"),
    path("create/", PurchaseCreateAPIView.as_view(), name="purchase-create"),
    path("<int:pk>/", PurchaseRetrieveAPIView.as_view(), name="purchase-detail"),
    path("<int:pk>/update/", PurchaseUpdateAPIView.as_view(), name="purchase-update"),
    path("<int:pk>/confirm/", PurchaseConfirmAPIView.as_view(), name="purchase-confirm"),
    path("<int:pk>/delete/", PurchaseDeleteAPIView.as_view(), name="purchase-delete"),
]