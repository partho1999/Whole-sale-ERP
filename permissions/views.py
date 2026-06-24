from django.shortcuts import (
    get_object_or_404,
)

from rest_framework.views import (
    APIView,
)

from rest_framework.response import (
    Response,
)

from rest_framework.permissions import (
    IsAuthenticated,
    IsAdminUser,
)

from .models import (
    Module,
    Action,
    Role,
    RoleCreationPermission,
)

from .serializers import (
    ModuleSerializer,
    ModuleCreateSerializer,

    ActionSerializer,
    ActionCreateSerializer,

    RoleSerializer,
    RoleCreateSerializer,

    AssignModulePermissionSerializer,
    AssignActionPermissionSerializer,

    AssignRoleCreationPermissionSerializer,
    RoleCreationPermissionSerializer,
)

from .services import (
    create_role,
    update_role,
    delete_role,

    create_module,
    update_module,
    delete_module,

    create_action,
    update_action,
    delete_action,

    assign_modules_to_role,
    assign_actions_to_role,

    get_sidebar_tree,
    get_user_permissions,

    assign_role_creation_permissions,
    get_creatable_roles,
)

class ModuleListCreateAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated,
        IsAdminUser,
    ]

    def get(
        self,
        request,
    ):

        modules = (
            Module.objects
            .select_related(
                "parent"
            )
            .all()
        )

        serializer = (
            ModuleSerializer(
                modules,
                many=True,
            )
        )

        return Response(
            serializer.data
        )

    def post(
        self,
        request,
    ):

        serializer = (
            ModuleCreateSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        module = create_module(
            **serializer.validated_data
        )

        return Response(
            ModuleSerializer(
                module
            ).data
        )
    
class ModuleDetailAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated,
        IsAdminUser,
    ]

    def get(
        self,
        request,
        pk,
    ):

        module = get_object_or_404(
            Module,
            pk=pk,
        )

        return Response(
            ModuleSerializer(
                module
            ).data
        )

    def put(
        self,
        request,
        pk,
    ):

        module = get_object_or_404(
            Module,
            pk=pk,
        )

        serializer = (
            ModuleCreateSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        module = update_module(
            module=module,
            **serializer.validated_data
        )

        return Response(
            ModuleSerializer(
                module
            ).data
        )

    def delete(
        self,
        request,
        pk,
    ):

        module = get_object_or_404(
            Module,
            pk=pk,
        )

        delete_module(
            module=module
        )

        return Response(
            {
                "message":
                "Module deleted."
            }
        )
    
class ActionListCreateAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated,
        IsAdminUser,
    ]

    def get(
        self,
        request,
    ):

        actions = (
            Action.objects.all()
        )

        serializer = (
            ActionSerializer(
                actions,
                many=True,
            )
        )

        return Response(
            serializer.data
        )

    def post(
        self,
        request,
    ):

        serializer = (
            ActionCreateSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        action = create_action(
            **serializer.validated_data
        )

        return Response(
            ActionSerializer(
                action
            ).data
        )
    
class ActionDetailAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated,
        IsAdminUser,
    ]

    def get(
        self,
        request,
        pk,
    ):

        action = get_object_or_404(
            Action,
            pk=pk,
        )

        return Response(
            ActionSerializer(
                action
            ).data
        )

    def put(
        self,
        request,
        pk,
    ):

        action = get_object_or_404(
            Action,
            pk=pk,
        )

        serializer = (
            ActionCreateSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        action = update_action(
            action=action,
            **serializer.validated_data
        )

        return Response(
            ActionSerializer(
                action
            ).data
        )

    def delete(
        self,
        request,
        pk,
    ):

        action = get_object_or_404(
            Action,
            pk=pk,
        )

        delete_action(
            action=action
        )

        return Response(
            {
                "message":
                "Action deleted."
            }
        )
    
class RoleListCreateAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated,
        IsAdminUser,
    ]

    def get(
        self,
        request,
    ):

        roles = (
            Role.objects.all()
        )

        serializer = (
            RoleSerializer(
                roles,
                many=True,
            )
        )

        return Response(
            serializer.data
        )

    def post(
        self,
        request,
    ):

        serializer = (
            RoleCreateSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        role = create_role(
            **serializer.validated_data
        )

        return Response(
            RoleSerializer(
                role
            ).data
        )
    
class RoleDetailAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated,
        IsAdminUser,
    ]

    def get(
        self,
        request,
        pk,
    ):

        role = get_object_or_404(
            Role,
            pk=pk,
        )

        return Response(
            RoleSerializer(
                role
            ).data
        )

    def put(
        self,
        request,
        pk,
    ):

        role = get_object_or_404(
            Role,
            pk=pk,
        )

        serializer = (
            RoleCreateSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        role = update_role(
            role=role,
            **serializer.validated_data
        )

        return Response(
            RoleSerializer(
                role
            ).data
        )

    def delete(
        self,
        request,
        pk,
    ):

        role = get_object_or_404(
            Role,
            pk=pk,
        )

        delete_role(
            role=role
        )

        return Response(
            {
                "message":
                "Role deleted."
            }
        )
    
class AssignModulePermissionAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated,
        IsAdminUser,
    ]

    def post(
        self,
        request,
    ):

        serializer = (
            AssignModulePermissionSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        role = get_object_or_404(
            Role,
            pk=serializer.validated_data[
                "role_id"
            ]
        )

        assign_modules_to_role(
            role=role,
            module_ids=serializer.validated_data[
                "module_ids"
            ]
        )

        return Response(
            {
                "message":
                "Modules assigned."
            }
        )
    
class AssignActionPermissionAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated,
        IsAdminUser,
    ]

    def post(
        self,
        request,
    ):

        serializer = (
            AssignActionPermissionSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        role = get_object_or_404(
            Role,
            pk=serializer.validated_data[
                "role_id"
            ]
        )

        module = get_object_or_404(
            Module,
            pk=serializer.validated_data[
                "module_id"
            ]
        )

        assign_actions_to_role(
            role=role,
            module=module,
            action_ids=serializer.validated_data[
                "action_ids"
            ]
        )

        return Response(
            {
                "message":
                "Actions assigned."
            }
        )
    
class SidebarAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        return Response(
            get_sidebar_tree(
                user=request.user
            )
        )
    
class MyPermissionsAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
    ):

        return Response(
            get_user_permissions(
                user=request.user
            )
        )
    
class AssignRoleCreationPermissionAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated,
        IsAdminUser,
    ]

    def post(
        self,
        request,
    ):

        serializer = (
            AssignRoleCreationPermissionSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        creator_role = get_object_or_404(
            Role,
            pk=serializer.validated_data[
                "creator_role_id"
            ]
        )

        assign_role_creation_permissions(
            creator_role=creator_role,
            target_role_ids=serializer.validated_data[
                "target_role_ids"
            ]
        )

        return Response(
            {
                "message":
                "Role creation permissions assigned."
            }
        )
    
class RoleCreationRuleListAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated,
        IsAdminUser,
    ]

    def get(
        self,
        request,
    ):

        rules = (
            RoleCreationPermission.objects
            .select_related(
                "creator_role",
                "target_role",
            )
            .all()
        )

        serializer = (
            RoleCreationPermissionSerializer(
                rules,
                many=True,
            )
        )

        return Response(
            serializer.data
        )
    
class CreatableRolesAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated,
    ]

    def get(
        self,
        request,
    ):

        roles = get_creatable_roles(
            user=request.user
        )

        serializer = (
            RoleSerializer(
                roles,
                many=True,
            )
        )

        return Response(
            serializer.data
        )