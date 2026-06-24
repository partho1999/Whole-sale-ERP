# permissions/management/commands/seed_roles.py
from django.core.management.base import BaseCommand
from permissions.models import Role

class Command(BaseCommand):
    help = "Seeds the absolute root superuser role into the database structure."

    def handle(self, *args, **options):
        # Atomically find or inject the specific row
        role, created = Role.objects.get_or_create(
            name="superuser",
            defaults={
                "description": "Root system bypass role automatically assigned to Django Superusers.",
                "is_system": True
            }
        )

        if created:
            self.stdout.write(
                self.style.SUCCESS("Successfully seeded 'superuser' role into the database.")
            )
        else:
            self.stdout.write(
                self.style.WARNING("The 'superuser' role row already exists. No action taken.")
            )