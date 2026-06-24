from django.db import models


class Module(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True,
    )

    code = models.CharField(
        max_length=100,
        unique=True,
    )

    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name="children",
    )

    icon = models.CharField(
        max_length=100,
        blank=True,
    )

    route = models.CharField(
        max_length=200,
        blank=True,
    )

    sort_order = models.IntegerField(
        default=0,
    )

    is_active = models.BooleanField(
        default=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = [
            "sort_order",
            "name",
        ]

    def __str__(self):
        return self.name


class Action(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True,
    )

    code = models.CharField(
        max_length=50,
        unique=True,
    )

    def __str__(self):
        return self.code


class Role(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True,
    )

    description = models.TextField(
        blank=True,
    )

    is_system = models.BooleanField(
        default=False,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    def __str__(self):
        return self.name


class RoleModulePermission(
    models.Model
):

    role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        related_name="module_permissions",
    )

    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        related_name="role_permissions",
    )

    class Meta:
        unique_together = (
            "role",
            "module",
        )

    def __str__(self):
        return (
            f"{self.role.name}"
            f" -> "
            f"{self.module.code}"
        )


class RoleActionPermission(
    models.Model
):

    role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        related_name="action_permissions",
    )

    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
    )

    action = models.ForeignKey(
        Action,
        on_delete=models.CASCADE,
    )

    class Meta:
        unique_together = (
            "role",
            "module",
            "action",
        )

    def __str__(self):
        return (
            f"{self.role.name}"
            f" -> "
            f"{self.module.code}"
            f"."
            f"{self.action.code}"
        )
    
class RoleCreationPermission(
    models.Model
):

    creator_role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        related_name="roles_can_create",
    )

    target_role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        related_name="creatable_by_roles",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        unique_together = (
            "creator_role",
            "target_role",
        )

    def __str__(self):
        return (
            f"{self.creator_role.name}"
            f" -> "
            f"{self.target_role.name}"
        )