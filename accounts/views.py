from django.http import Http404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import User
from .serializers import UserSerializer


class UserListCreateAPIView(APIView):
    """
    Handles listing users and creating users based on a strict 3-tier hierarchy:
    1. Superuser   -> Can create: Manager, Storekeeper, Accountant, Customer
    2. Manager     -> Can create: Storekeeper, Accountant, Customer
    3. Storekeeper -> Can create: Customer
    """
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        creator = request.user
        target_role = request.data.get('role', 'customer') # Defaults to customer if not provided

        # --- Rule 1: Superuser Permissions ---
        if creator.is_superuser:
            # Prevent creating a superuser through this endpoint
            if target_role == 'superuser':
                return Response(
                    {"detail": "Superusers cannot be created via this endpoint."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # --- Rule 2: Manager Permissions ---
        elif creator.role == 'manager':
            # Managers cannot create Managers or Superusers
            if target_role in ['manager', 'superuser']:
                return Response(
                    {"detail": "Managers can only create Storekeepers, Accountants, or Customers."},
                    status=status.HTTP_403_FORBIDDEN
                )

        # --- Rule 3: Storekeeper Permissions ---
        elif creator.role == 'storekeeper':
            # Storekeepers can ONLY create Customers
            if target_role != 'customer':
                return Response(
                    {"detail": "Storekeepers are only permitted to create Customers."},
                    status=status.HTTP_403_FORBIDDEN
                )

        # --- Rule 4: Accountants and Customers ---
        else:
            return Response(
                {"detail": "Your role does not have permission to create users."},
                status=status.HTTP_403_FORBIDDEN
            )

        # Save the user if hierarchy validations pass
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserDetailAPIView(APIView):
    """
    Handles retrieving, updating, and deleting a single user by primary key (pk).
    Maps to path like: /api/users/<int:pk>/
    """
    permission_classes = [IsAuthenticated]

    def _get_object(self, pk):
        try:
            return User.objects.get(pk=pk)
        except User.DoesNotExist:
            raise Http404

    def get(self, request, pk, *args, **kwargs):
        user = self._get_object(pk)
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk, *args, **kwargs):
        user = self._get_object(pk)
        # Use partial=True inside the argument list if you want PATCH behavior
        serializer = UserSerializer(user, data=request.data) 
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk, *args, **kwargs):
        user = self._get_object(pk)
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)