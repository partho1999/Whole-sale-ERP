from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import Return

from .serializers import (
    ReturnCreateSerializer,
    ReturnSerializer,
)

from .services import (
    create_return,
    confirm_return,
    delete_return,
)


class ReturnCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ReturnCreateSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        return_obj = create_return(
            **serializer.validated_data,
            user=request.user,
        )

        return Response(
            ReturnSerializer(
                return_obj
            ).data,
            status=status.HTTP_201_CREATED,
        )


class ReturnListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        returns = (
            Return.objects
            .select_related(
                "customer",
                "supplier",
                "warehouse",
            )
            .prefetch_related(
                "items"
            )
            .order_by("-id")
        )

        serializer = ReturnSerializer(
            returns,
            many=True,
        )

        return Response(
            serializer.data
        )


class ReturnRetrieveAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        return_obj = get_object_or_404(
            Return.objects
            .select_related(
                "customer",
                "supplier",
                "warehouse",
            )
            .prefetch_related(
                "items"
            ),
            pk=pk,
        )

        serializer = ReturnSerializer(
            return_obj
        )

        return Response(
            serializer.data
        )


class ReturnConfirmAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        return_obj = get_object_or_404(
            Return,
            pk=pk,
        )

        confirm_return(
            return_obj=return_obj,
            user=request.user,
        )

        return Response(
            {
                "message":
                "Return confirmed successfully"
            }
        )


class ReturnDeleteAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):

        return_obj = get_object_or_404(
            Return,
            pk=pk,
        )

        delete_return(
            return_obj=return_obj,
        )

        return Response(
            {
                "message":
                "Return deleted successfully"
            }
        )