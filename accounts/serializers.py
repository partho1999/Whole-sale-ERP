from rest_framework import serializers
from rest_framework_simplejwt.serializers import (
    TokenObtainPairSerializer,
)

from .models import User


class UserSerializer(
    serializers.ModelSerializer
):

    password = serializers.CharField(
        write_only=True,
        required=True,
    )

    role_name = serializers.CharField(
        source="role.name",
        read_only=True,
    )

    class Meta:

        model = User

        fields = [
            "id",
            "username",
            "email",
            "password",
            "first_name",
            "last_name",
            "phone",
            "role",
            "role_name",
            "is_active",
        ]

    def create(
        self,
        validated_data,
    ):

        password = validated_data.pop(
            "password"
        )

        user = User.objects.create_user(
            password=password,
            **validated_data,
        )

        return user

    def update(
        self,
        instance,
        validated_data,
    ):

        password = validated_data.pop(
            "password",
            None,
        )

        for attr, value in (
            validated_data.items()
        ):
            setattr(
                instance,
                attr,
                value,
            )

        if password:
            instance.set_password(
                password
            )

        instance.save()

        return instance


class MyTokenObtainPairSerializer(
    TokenObtainPairSerializer
):

    @classmethod
    def get_token(
        cls,
        user,
    ):

        token = super().get_token(
            user
        )

        token["username"] = (
            user.username
        )

        token["role"] = (
            user.role.name
            if user.role
            else None
        )

        token["role_id"] = (
            user.role.id
            if user.role
            else None
        )

        token["is_superuser"] = (
            user.is_superuser
        )

        return token

    def validate(
        self,
        attrs,
    ):

        data = super().validate(
            attrs
        )

        data["username"] = (
            self.user.username
        )

        data["role"] = (
            self.user.role.name
            if self.user.role
            else None
        )

        data["role_id"] = (
            self.user.role.id
            if self.user.role
            else None
        )

        data["is_superuser"] = (
            self.user.is_superuser
        )

        return data