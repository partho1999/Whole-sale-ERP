# accounts/managers.py
from django.contrib.auth.models import UserManager
from django.core.management.base import CommandError

class ERPUserManager(UserManager):
    """
    Custom manager to intercept command-line user creation workflows.
    Ensures that the 'superuser' role row exists before allowing a superuser account to be made.
    """
    def create_superuser(self, username, email=None, password=None, **extra_fields):
        from permissions.models import Role

        # Strict lookup constraint check
        try:
            system_role = Role.objects.get(name="superuser", is_system=True)
        except Role.DoesNotExist:
            # Drop the execution thread and notify the developer with explicit terminal feedback
            raise CommandError(
                "\n"
                "========================================================================\n"
                "❌ ARCHITECTURAL ACCESS ERROR: Missing Required System Roles!\n"
                "========================================================================\n"
                "The 'superuser' role record was not detected inside the database tables.\n"
                "You must pre-populate your system metadata before creating a user.\n\n"
                "👉 FIX: Run this command in your terminal first:\n"
                "   python manage.py seed_roles\n"
                "========================================================================"
            )

        # Apply the validated system role mapping directly to the new profile metadata payload
        extra_fields.setdefault('role', system_role)
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self._create_user(username, email, password, **extra_fields)