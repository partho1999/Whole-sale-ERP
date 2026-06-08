from django.urls import path

from .views import (
    ReturnCreateAPIView,
    ReturnListAPIView,
    ReturnRetrieveAPIView,
    ReturnConfirmAPIView,
    ReturnDeleteAPIView,
)

urlpatterns = [

    path(
        "",
        ReturnCreateAPIView.as_view(),
        name="return-create",
    ),

    path(
        "list/",
        ReturnListAPIView.as_view(),
        name="return-list",
    ),

    path(
        "<int:pk>/",
        ReturnRetrieveAPIView.as_view(),
        name="return-detail",
    ),

    path(
        "<int:pk>/confirm/",
        ReturnConfirmAPIView.as_view(),
        name="return-confirm",
    ),

    path(
        "<int:pk>/delete/",
        ReturnDeleteAPIView.as_view(),
        name="return-delete",
    ),
]