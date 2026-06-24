from django.contrib import admin

from .models import (
   Module,
   Action,
   RoleModulePermission,
   Role,
   RoleActionPermission,
   RoleCreationPermission,
)

admin.site.register(Module)
admin.site.register(Action)
admin.site.register(RoleModulePermission)
admin.site.register(Role)
admin.site.register(RoleActionPermission)
admin.site.register(RoleCreationPermission)