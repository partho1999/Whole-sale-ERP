from rest_framework import serializers

from .models import (
    Module,
    Action,
    Role,
    RoleModulePermission,
    RoleActionPermission,
    RoleCreationPermission,
)


# -------------------------
# Module
# -------------------------
class ModuleSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Module

        fields = "__all__"


class ModuleCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Module
        fields = [
            "name",
            "code",
            "parent",
            "icon",
            "route",
            "sort_order",
            "is_active",
        ]
        extra_kwargs = {
            "code": {"required": False}
        }

    def validate(self, attrs):
        attrs["code"] = "_".join(
            attrs["name"].lower().split()
        )
        return attrs


# -------------------------
# Action
# -------------------------
class ActionSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Action

        fields = "__all__"

class ActionCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Action
        fields = [
            "name",
            "code",
        ]
        extra_kwargs = {
            "code": {"required": False}
        }

    def validate(self, attrs):
        attrs["code"] = "_".join(
            attrs["name"].lower().split()
        )
        return attrs


# -------------------------
# Role
# -------------------------
class RoleSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Role

        fields = "__all__"


class RoleCreateSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Role

        fields = [
            "name",
            "description",
            "is_system",
        ]


# -------------------------
# Role Module Permission
# -------------------------
class RoleModulePermissionSerializer(
    serializers.ModelSerializer
):

    role_name = serializers.CharField(
        source="role.name",
        read_only=True,
    )

    module_name = serializers.CharField(
        source="module.name",
        read_only=True,
    )

    class Meta:

        model = RoleModulePermission

        fields = [
            "id",
            "role",
            "role_name",
            "module",
            "module_name",
        ]


# -------------------------
# Assign Modules To Role
# -------------------------
class AssignModulePermissionSerializer(
    serializers.Serializer
):

    role_id = serializers.IntegerField()

    module_ids = serializers.ListField(
        child=serializers.IntegerField(),
        allow_empty=False,
    )


# -------------------------
# Role Action Permission
# -------------------------
class RoleActionPermissionSerializer(
    serializers.ModelSerializer
):

    role_name = serializers.CharField(
        source="role.name",
        read_only=True,
    )

    module_name = serializers.CharField(
        source="module.name",
        read_only=True,
    )

    action_name = serializers.CharField(
        source="action.name",
        read_only=True,
    )

    class Meta:

        model = RoleActionPermission

        fields = [
            "id",
            "role",
            "role_name",
            "module",
            "module_name",
            "action",
            "action_name",
        ]


# -------------------------
# Assign Actions To Role
# -------------------------
class AssignActionPermissionSerializer(
    serializers.Serializer
):

    role_id = serializers.IntegerField()

    module_id = serializers.IntegerField()

    action_ids = serializers.ListField(
        child=serializers.IntegerField(),
        allow_empty=False,
    )

class RoleCreationPermissionSerializer(
    serializers.ModelSerializer
):

    creator_role_name = serializers.CharField(
        source="creator_role.name",
        read_only=True,
    )

    target_role_name = serializers.CharField(
        source="target_role.name",
        read_only=True,
    )

    class Meta:

        model = RoleCreationPermission

        fields = [
            "id",
            "creator_role",
            "creator_role_name",
            "target_role",
            "target_role_name",
            "created_at",
        ]

# -------------------------
# Assign Role Creation Permission
# -------------------------

class AssignRoleCreationPermissionSerializer(
    serializers.Serializer
):

    creator_role_id = serializers.IntegerField()

    target_role_ids = serializers.ListField(
        child=serializers.IntegerField(),
        allow_empty=False,
    )