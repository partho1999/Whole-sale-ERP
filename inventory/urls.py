from django.urls import path

from .views import (
    # Warehouse Views
    WarehouseListAPIView,
    WarehouseCreateAPIView,
    WarehouseDetailAPIView,
    WarehouseUpdateAPIView,
    WarehouseDeleteAPIView,

    # Stock Views
    StockListAPIView,
    StockDetailAPIView,

    # Stock Transaction Views
    StockTransactionListAPIView,
    StockTransactionDetailAPIView,
)

urlpatterns = [

    # =====================================
    # WAREHOUSES
    # =====================================

    path(
        "warehouses/",
        WarehouseListAPIView.as_view(),
        name="warehouse-list",
    ),

    path(
        "warehouses/create/",
        WarehouseCreateAPIView.as_view(),
        name="warehouse-create",
    ),

    path(
        "warehouses/<int:pk>/",
        WarehouseDetailAPIView.as_view(),
        name="warehouse-detail",
    ),

    path(
        "warehouses/<int:pk>/update/",
        WarehouseUpdateAPIView.as_view(),
        name="warehouse-update",
    ),

    path(
        "warehouses/<int:pk>/delete/",
        WarehouseDeleteAPIView.as_view(),
        name="warehouse-delete",
    ),

    # =====================================
    # STOCKS
    # =====================================

    path(
        "stocks/",
        StockListAPIView.as_view(),
        name="stock-list",
    ),

    path(
        "stocks/<int:pk>/",
        StockDetailAPIView.as_view(),
        name="stock-detail",
    ),

    # =====================================
    # STOCK TRANSACTIONS
    # =====================================

    path(
        "stock-transactions/",
        StockTransactionListAPIView.as_view(),
        name="stock-transaction-list",
    ),

    path(
        "stock-transactions/<int:pk>/",
        StockTransactionDetailAPIView.as_view(),
        name="stock-transaction-detail",
    ),
]