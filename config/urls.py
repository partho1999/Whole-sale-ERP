from django.contrib import admin
from django.urls import path, include
# Import SimpleJWT built-in token views
from accounts.views import MyTokenObtainPairView, LogoutView
from rest_framework_simplejwt.views import TokenRefreshView


urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Login (returns access, refresh, username, and role)
    path("api/auth/login/", MyTokenObtainPairView.as_view(), name="token_obtain_pair"),
    # Token refreshing
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    # Logout (Blacklists the provided refresh token)
    path("api/auth/logout/", LogoutView.as_view(), name="auth_logout"),
    
    path("api/auth/", include("accounts.urls")),
    path("api/products/", include("products.urls")),
    path("api/inventory/", include("inventory.urls")),
    path("api/customers/", include("customers.urls")),
    path("api/suppliers/", include("suppliers.urls")),
    path("api/purchases/", include("purchases.urls")),
    path("api/sales/", include("sales.urls")),
    path("api/payments/", include("payments.urls")),
    path("api/returns/", include("returns.urls")),
    path("api/adjustments/", include("adjustments.urls")),
    path("api/reports/", include("reports.urls")),
    path('api/permissions/', include('permissions.urls')),
]