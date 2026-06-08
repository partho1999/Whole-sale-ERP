from django.urls import path

from .views import (
    PurchaseCreateAPIView,
    PurchaseListAPIView,
    PurchaseRetrieveAPIView,
    PurchaseUpdateAPIView,
    PurchaseConfirmAPIView,
    PurchaseDeleteAPIView,
)

urlpatterns = [

    # CREATE DRAFT PURCHASE
    path(
        "",
        PurchaseCreateAPIView.as_view(),
        name="purchase-create",
    ),

    # LIST PURCHASES
    path(
        "list/",
        PurchaseListAPIView.as_view(),
        name="purchase-list",
    ),

    # PURCHASE DETAIL
    path(
        "<int:pk>/",
        PurchaseRetrieveAPIView.as_view(),
        name="purchase-detail",
    ),

    # UPDATE DRAFT ONLY
    path(
        "<int:pk>/update/",
        PurchaseUpdateAPIView.as_view(),
        name="purchase-update",
    ),

    # CONFIRM PURCHASE (POST STOCK + LEDGER)
    path(
        "<int:pk>/confirm/",
        PurchaseConfirmAPIView.as_view(),
        name="purchase-confirm",
    ),

    # DELETE DRAFT ONLY
    path(
        "<int:pk>/delete/",
        PurchaseDeleteAPIView.as_view(),
        name="purchase-delete",
    ),
]