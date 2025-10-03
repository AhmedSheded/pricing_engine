from rest_framework import viewsets, status
from rest_framework.response import Response
from django.db.models import Prefetch
from .models import Product, Building
from .serializers import ProductSerializer, BuildingSerializer
from .filters import ProductFilter
from apps.pricing.models import PriceRecommendation
from apps.pricing.serializers import PriceRecommendationSerializer
from apps.core.permissions import IsPricingManager

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filterset_class = ProductFilter

class BuildingViewSet(viewsets.ModelViewSet):
    queryset = Building.objects.all()
    serializer_class = BuildingSerializer

class GroupedByBuildingView(viewsets.ViewSet):
    permission_classes = [IsPricingManager]

    def list(self, request):
        buildings = Building.objects.prefetch_related(
            Prefetch('buildingproduct_set__product__pricerecommendation_set',
                     queryset=PriceRecommendation.objects.filter(status='PENDING'),
                     to_attr='recommendations')
        ).all()

        data = []
        for building in buildings:
            building_data = {'building': building.name, 'products': []}
            for bp in building.buildingproduct_set.all():
                product = bp.product
                rec = product.recommendations[0] if product.recommendations else None
                product_data = {
                    'room_name': product.room_name,
                    'number_of_beds': product.number_of_beds,
                    'feature1': product.room_type,  # Example
                    'feature2': 'Private Pool' if product.has_private_pool else 'None',
                    'current_price': rec.current_price if rec else None,
                    'recommended_price': rec.recommended_price if rec else None,
                }
                building_data['products'].append(product_data)
            data.append(building_data)
        return Response(data)