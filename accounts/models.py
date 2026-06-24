# accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.exceptions import ValidationError
from .managers import ERPUserManager

class User(AbstractUser):
    role = models.ForeignKey(
        'permissions.Role', 
        on_delete=models.PROTECT, 
        null=True, 
        blank=True,
        related_name="users"
    )
    phone = models.CharField(max_length=20, blank=True, null=True)

    objects = ERPUserManager()

    def __str__(self):
        return self.username

    def save(self, *args, **kwargs):
        """
        Applies identical error logic when updates are processed via admin dashboards or scripts.
        """
        if self.is_superuser and not self.role_id:
            from permissions.models import Role
            try:
                self.role = Role.objects.get(name="superuser", is_system=True)
            except Role.DoesNotExist:
                raise ValidationError(
                    "Cannot assign superuser privileges. Please execute 'python manage.py seed_roles' "
                    "to initialize the core system role dependencies."
                )
        super().save(*args, **kwargs)