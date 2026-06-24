from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # 1. Display fields in the main table list view
    list_display = ("username", "email", "role", "phone", "is_staff")
    
    # 2. Add structural sidebar filters
    list_filter = ("role", "is_staff", "is_superuser", "is_active")
    
    # 3. Inject custom fields into the User Editing change form
    fieldsets = UserAdmin.fieldsets + (
        ("Profile Information", {"fields": ("role", "phone")}),
    )
    
    # 4. Inject custom fields into the "Add User" creation form
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Profile Information", {"fields": ("role", "phone")}),
    )