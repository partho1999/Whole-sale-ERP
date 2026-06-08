from django.urls import path

from .views import (
    WarehouseListCreateAPIView,
    WarehouseDetailAPIView,
    StockListAPIView,
    StockDetailAPIView,
    StockTransactionListAPIView,
    StockTransactionDetailAPIView,
)

urlpatterns = [
    path(
        "warehouses/",
        WarehouseListCreateAPIView.as_view(),
    ),

    path(
        "warehouses/<int:pk>/",
        WarehouseDetailAPIView.as_view(),
    ),

    path(
        "stocks/",
        StockListAPIView.as_view(),
    ),

    path(
        "stocks/<int:pk>/",
        StockDetailAPIView.as_view(),
    ),

    path(
        "stock-transactions/",
        StockTransactionListAPIView.as_view(),
    ),

    path(
        "stock-transactions/<int:pk>/",
        StockTransactionDetailAPIView.as_view(),
    ),
]