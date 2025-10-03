from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, BuildingViewSet, GroupedByBuildingView

router = DefaultRouter()
router.register(r'', ProductViewSet)
router.register(r'buildings', BuildingViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('grouped-by-building/', GroupedByBuildingView.as_view({'get': 'list'})),
]