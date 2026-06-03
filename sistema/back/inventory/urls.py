from django.urls import include, path
from rest_framework.routers import DefaultRouter
try:
    from rest_framework_simplejwt.views import TokenRefreshView
except Exception:
    TokenRefreshView = None

from .views import (
    CustomTokenObtainPairView,
    MeView,
    ProductViewSet,
    RegisterView,
    StockMovementCreateView,
    StockMovementViewSet,
)

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'movements', StockMovementViewSet, basename='movement')

urlpatterns = [
    path('', include(router.urls)),
    path('token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('me/', MeView.as_view(), name='me'),
    path('register/', RegisterView.as_view(), name='register'),
    path('movements/create/', StockMovementCreateView.as_view(), name='movement-create'),
]

if TokenRefreshView is not None:
    urlpatterns += [
        path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    ]