from rest_framework import serializers
from .models import User


class UserSerializer(serializers.ModelSerializer):
    # Ensure the password is write-only so it never leaks in GET requests
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "password",  # Explicitly add password to fields
            "first_name",
            "last_name",
            "phone",
            "role",
            "is_active",
        ]

    def create(self, validated_data):
        """
        Intercept creation to use Django's proper create_user method 
        which handles password hashing safely.
        """
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            phone=validated_data.get('phone', ''),
            role=validated_data.get('role', 'sales'), # Falls back to default
        )
        return user