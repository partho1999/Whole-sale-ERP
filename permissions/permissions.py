from rest_framework.permissions import (
    BasePermission,
)

from .services import (
    has_module_access,
    has_action_access,
)


class DynamicPermission(
    BasePermission
):
    """
    Generic permission engine.

    Usage:

    class ProductListAPIView(APIView):

        permission_classes = [
            IsAuthenticated,
            DynamicPermission,
        ]

        module_code = "products"

        action_code = "view"


    class ProductCreateAPIView(APIView):

        permission_classes = [
            IsAuthenticated,
            DynamicPermission,
        ]

        module_code = "products"

        action_code = "create"
    """

    message = (
        "You do not have permission "
        "to perform this action."
    )

    def has_permission(
        self,
        request,
        view,
    ):

        user = request.user

        # Must be authenticated
        if not user.is_authenticated:
            return False

        # Superuser bypass
        if user.is_superuser:
            return True

        module_code = getattr(
            view,
            "module_code",
            None,
        )

        action_code = getattr(
            view,
            "action_code",
            None,
        )

        # No permission declared
        if (
            not module_code
            or not action_code
        ):
            return True

        # Module access check
        if not has_module_access(
            user=user,
            module_code=module_code,
        ):
            self.message = (
                f"You do not have access "
                f"to module '{module_code}'."
            )
            return False

        # Action access check
        if not has_action_access(
            user=user,
            module_code=module_code,
            action_code=action_code,
        ):
            self.message = (
                f"You do not have permission "
                f"'{module_code}.{action_code}'."
            )
            return False

        return True