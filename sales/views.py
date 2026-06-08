from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import Sale

from .serializers import (
    SaleCreateSerializer,
    SaleSerializer,
)

from .services import (
    create_sale,
    confirm_sale,
    update_sale,
    delete_sale,
)

class SaleCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = SaleCreateSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        sale = create_sale(
            **serializer.validated_data,
            user=request.user
        )

        return Response(
            SaleSerializer(sale).data,
            status=status.HTTP_201_CREATED
        )
    
class SaleListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        sales = Sale.objects.all().order_by("-id")

        return Response(
            SaleSerializer(sales, many=True).data
        )
    
class SaleConfirmAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        sale = get_object_or_404(Sale, pk=pk)

        sale = confirm_sale(
            sale=sale,
            user=request.user
        )

        return Response({
            "message": "Sale confirmed successfully",
            "sale_id": sale.id
        })
    
class SaleRetrieveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        sale = get_object_or_404(Sale, pk=pk)

        return Response(
            SaleSerializer(sale).data
        )



class SaleUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, pk):

        sale = get_object_or_404(Sale, pk=pk)

        serializer = SaleCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        sale = update_sale(
            sale=sale,
            **serializer.validated_data,
            user=request.user
        )

        return Response(SaleSerializer(sale).data)
    

class SaleDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(
        self,
        request,
        pk,
    ):

        sale = get_object_or_404(
            Sale,
            pk=pk,
        )

        delete_sale(
            sale=sale,
        )

        return Response(
            {
                "message":
                "Sale deleted successfully"
            }
        )