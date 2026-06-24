from django.http import Http404
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User
from .serializers import UserSerializer, MyTokenObtainPairSerializer
from django.shortcuts import get_object_or_404

from permissions.models import Role
from permissions.services import (
    can_create_role,
)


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

    def post(
        self,
        request,
        *args,
        **kwargs,
    ):

        role_id = request.data.get(
            "role"
        )

        if not role_id:

            return Response(
                {
                    "detail":
                    "Role is required."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        target_role = get_object_or_404(
            Role,
            pk=role_id,
        )

        if not can_create_role(
            user=request.user,
            target_role=target_role,
        ):

            return Response(
                {
                    "detail":
                    (
                        f"You are not allowed "
                        f"to create users with role "
                        f"'{target_role.name}'."
                    )
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        serializer = UserSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
        )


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
    
# 1. Custom Login View
class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer


# 2. Blacklist Logout View
class LogoutView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        try:
            # Simple JWT tracks active sessions via refresh tokens. 
            # Blacklisting it logs the user out.
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"detail": "Successfully logged out."}, status=status.HTTP_205_RESET_CONTENT)
        except Exception as e:
            return Response({"error": "Invalid token or token missing."}, status=status.HTTP_400_BAD_REQUEST)