from django.db import transaction

from rest_framework.exceptions import (
    ValidationError,
)

from .models import (
    Role,
    Module,
    Action,
    RoleModulePermission,
    RoleActionPermission,
    RoleCreationPermission,
)


# ==================================================
# ROLE SERVICES
# ==================================================

@transaction.atomic
def create_role(
    *,
    name,
    description="",
    is_system=False,
):

    if Role.objects.filter(
        name__iexact=name
    ).exists():

        raise ValidationError(
            "Role already exists."
        )

    return Role.objects.create(
        name=name,
        description=description,
        is_system=is_system,
    )


@transaction.atomic
def update_role(
    *,
    role,
    name,
    description="",
):

    existing = (
        Role.objects
        .exclude(id=role.id)
        .filter(
            name__iexact=name
        )
        .exists()
    )

    if existing:

        raise ValidationError(
            "Role name already exists."
        )

    role.name = name

    role.description = description

    role.save()

    return role


@transaction.atomic
def delete_role(
    *,
    role,
):

    if role.is_system:

        raise ValidationError(
            "System role cannot be deleted."
        )

    role.delete()

    return True


# ==================================================
# MODULE SERVICES
# ==================================================

@transaction.atomic
def create_module(
    *,
    name,
    code,
    parent=None,
    icon="",
    route="",
    sort_order=0,
    is_active=True,
):

    if Module.objects.filter(
        code__iexact=code
    ).exists():

        raise ValidationError(
            "Module code already exists."
        )

    return Module.objects.create(
        name=name,
        code=code.lower(),
        parent=parent,
        icon=icon,
        route=route,
        sort_order=sort_order,
        is_active=is_active,
    )


@transaction.atomic
def update_module(
    *,
    module,
    name,
    code,
    parent=None,
    icon="",
    route="",
    sort_order=0,
    is_active=True,
):

    module.name = name

    module.code = code.lower()

    module.parent = parent

    module.icon = icon

    module.route = route

    module.sort_order = sort_order

    module.is_active = is_active

    module.save()

    return module


@transaction.atomic
def delete_module(
    *,
    module,
):

    module.delete()

    return True


# ==================================================
# ACTION SERVICES
# ==================================================

@transaction.atomic
def create_action(
    *,
    name,
    code,
):

    if Action.objects.filter(
        code__iexact=code
    ).exists():

        raise ValidationError(
            "Action already exists."
        )

    return Action.objects.create(
        name=name,
        code=code.lower(),
    )


@transaction.atomic
def update_action(
    *,
    action,
    name,
    code,
):

    action.name = name

    action.code = code.lower()

    action.save()

    return action


@transaction.atomic
def delete_action(
    *,
    action,
):

    action.delete()

    return True


# ==================================================
# ROLE MODULE PERMISSION
# ==================================================

@transaction.atomic
def assign_modules_to_role(
    *,
    role,
    module_ids,
):

    RoleModulePermission.objects.filter(
        role=role
    ).delete()

    permissions = []

    modules = Module.objects.filter(
        id__in=module_ids
    )

    for module in modules:

        permissions.append(
            RoleModulePermission(
                role=role,
                module=module,
            )
        )

    RoleModulePermission.objects.bulk_create(
        permissions
    )

    return True


# ==================================================
# ROLE ACTION PERMISSION
# ==================================================

@transaction.atomic
def assign_actions_to_role(
    *,
    role,
    module,
    action_ids,
):

    RoleActionPermission.objects.filter(
        role=role,
        module=module,
    ).delete()

    permissions = []

    actions = Action.objects.filter(
        id__in=action_ids
    )

    for action in actions:

        permissions.append(
            RoleActionPermission(
                role=role,
                module=module,
                action=action,
            )
        )

    RoleActionPermission.objects.bulk_create(
        permissions
    )

    return True


# ==================================================
# ACCESS CHECKERS
# ==================================================

def has_module_access(
    *,
    user,
    module_code,
):

    if user.is_superuser:
        return True

    if not user.role:
        return False

    return (
        RoleModulePermission.objects.filter(
            role=user.role,
            module__code=module_code,
        ).exists()
    )


def has_action_access(
    *,
    user,
    module_code,
    action_code,
):

    if user.is_superuser:
        return True

    if not user.role:
        return False

    return (
        RoleActionPermission.objects.filter(
            role=user.role,
            module__code=module_code,
            action__code=action_code,
        ).exists()
    )


# ==================================================
# USER PERMISSIONS
# ==================================================

def get_user_permissions(
    *,
    user,
):

    if user.is_superuser:

        return {
            "is_superuser": True,
            "permissions": ["*"],
            "can_create_roles": ["*"],
        }

    permissions = (
        RoleActionPermission.objects
        .filter(
            role=user.role
        )
        .select_related(
            "module",
            "action",
        )
    )

    data = [
        f"{permission.module.code}.{permission.action.code}"
        for permission in permissions
    ]

    creation_permissions = (
        RoleCreationPermission.objects
        .filter(
            creator_role=user.role
        )
        .select_related(
            "target_role"
        )
    )

    can_create_roles = [
        permission.target_role.name
        for permission in creation_permissions
    ]

    return {
        "is_superuser": False,
        "permissions": data,
        "can_create_roles": can_create_roles,
    }

# ==================================================
# SIDEBAR MODULES
# ==================================================

def get_user_modules(
    *,
    user,
):

    if user.is_superuser:

        return (
            Module.objects
            .filter(
                is_active=True
            )
            .order_by(
                "sort_order"
            )
        )

    return (
        Module.objects
        .filter(
            role_permissions__role=user.role,
            is_active=True,
        )
        .distinct()
        .order_by(
            "sort_order"
        )
    )


def get_sidebar_tree(
    *,
    user,
):

    modules = get_user_modules(
        user=user
    )

    parents = modules.filter(
        parent__isnull=True
    )

    data = []

    for parent in parents:

        children = (
            modules.filter(
                parent=parent
            )
            .order_by(
                "sort_order"
            )
        )

        data.append(
            {
                "id": parent.id,
                "name": parent.name,
                "code": parent.code,
                "icon": parent.icon,
                "route": parent.route,
                "children": [
                    {
                        "id": child.id,
                        "name": child.name,
                        "code": child.code,
                        "route": child.route,
                    }
                    for child in children
                ],
            }
        )

    return data

# ==================================================
# ROLE CREATION PERMISSIONS
# ==================================================

@transaction.atomic
def assign_role_creation_permissions(
    *,
    creator_role,
    target_role_ids,
):
    RoleCreationPermission.objects.filter(
        creator_role=creator_role
    ).delete()

    target_roles = Role.objects.filter(
        id__in=target_role_ids
    )

    RoleCreationPermission.objects.bulk_create(
        [
            RoleCreationPermission(
                creator_role=creator_role,
                target_role=target_role,
            )
            for target_role in target_roles
        ]
    )

    return True


def can_create_role(
    *,
    user,
    target_role,
):
    if user.is_superuser:
        return True

    if not user.role:
        return False

    return RoleCreationPermission.objects.filter(
        creator_role=user.role,
        target_role=target_role,
    ).exists()


# ==================================================
# ROLE CREATION HELPERS
# ==================================================

def get_creatable_roles(
    *,
    user,
):
    if user.is_superuser:
        return Role.objects.all()

    if not user.role:
        return Role.objects.none()

    return (
        Role.objects.filter(
            creatable_by_roles__creator_role=user.role
        )
        .distinct()
        .order_by("name")
    )