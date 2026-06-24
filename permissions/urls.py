from django.urls import path

from .views import (
    ModuleListCreateAPIView,
    ModuleDetailAPIView,

    ActionListCreateAPIView,
    ActionDetailAPIView,

    RoleListCreateAPIView,
    RoleDetailAPIView,

    AssignModulePermissionAPIView,
    AssignActionPermissionAPIView,

    SidebarAPIView,
    MyPermissionsAPIView,

    AssignRoleCreationPermissionAPIView,
    RoleCreationRuleListAPIView,
    CreatableRolesAPIView,
)

urlpatterns = [

    # =====================================
    # MODULES
    # =====================================

    path(
        "modules/",
        ModuleListCreateAPIView.as_view(),
    ),

    path(
        "modules/<int:pk>/",
        ModuleDetailAPIView.as_view(),
    ),

    # =====================================
    # ACTIONS
    # =====================================

    path(
        "actions/",
        ActionListCreateAPIView.as_view(),
    ),

    path(
        "actions/<int:pk>/",
        ActionDetailAPIView.as_view(),
    ),

    # =====================================
    # ROLES
    # =====================================

    path(
        "roles/",
        RoleListCreateAPIView.as_view(),
    ),

    path(
        "roles/<int:pk>/",
        RoleDetailAPIView.as_view(),
    ),

    # =====================================
    # PERMISSION ASSIGNMENT
    # =====================================

    path(
        "assign-modules/",
        AssignModulePermissionAPIView.as_view(),
    ),

    path(
        "assign-actions/",
        AssignActionPermissionAPIView.as_view(),
    ),

    # =====================================
    # CURRENT USER
    # =====================================

    path(
        "sidebar/",
        SidebarAPIView.as_view(),
    ),

    path(
        "my-permissions/",
        MyPermissionsAPIView.as_view(),
    ),
    
    path(
        "assign-role-creations/",
        AssignRoleCreationPermissionAPIView.as_view(),
    ),

    path(
        "role-creation-rules/",
        RoleCreationRuleListAPIView.as_view(),
    ),

    path(
        "creatable-roles/",
        CreatableRolesAPIView.as_view(),
    ),
]