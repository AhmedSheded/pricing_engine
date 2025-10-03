import pytest
from apps.products.serializers import ProductSerializer
from .test_models import ProductFactory

@pytest.mark.django_db
def test_product_serializer():
    product = ProductFactory()
    serializer = ProductSerializer(product)
    data = serializer.data
    assert data['room_name'] == 'Test Room'
    