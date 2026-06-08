from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    ROLE_CHOICES = [
        ("manager", "Manager"),
        ("storekeeper", "Storekeeper"),
        ("accountant", "Accountant"),
        ("customer", "Customer"),  # Replaced sales with customer
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="customer",       # Updated baseline default to match your new role
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.username