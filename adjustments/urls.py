from django.urls import path

from .views import (
    StockAdjustmentCreateAPIView,
    StockAdjustmentListAPIView,
    StockAdjustmentRetrieveAPIView,
    StockAdjustmentConfirmAPIView,
    StockAdjustmentDeleteAPIView,
)

urlpatterns = [

    path(
        "",
        StockAdjustmentCreateAPIView.as_view(),
        name="adjustment-create",
    ),

    path(
        "list/",
        StockAdjustmentListAPIView.as_view(),
        name="adjustment-list",
    ),

    path(
        "<int:pk>/",
        StockAdjustmentRetrieveAPIView.as_view(),
        name="adjustment-detail",
    ),

    path(
        "<int:pk>/confirm/",
        StockAdjustmentConfirmAPIView.as_view(),
        name="adjustment-confirm",
    ),

    path(
        "<int:pk>/delete/",
        StockAdjustmentDeleteAPIView.as_view(),
        name="adjustment-delete",
    ),
]