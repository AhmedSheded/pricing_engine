import pytest
from django.db import IntegrityError
from apps.products.models import Product, Building, BuildingProduct
from factory.django import DjangoModelFactory
import factory

class ProductFactory(DjangoModelFactory):
    class Meta:
        model = Product

    room_name = 'Test Room'
    arrival_date = '2025-05-01'
    number_of_beds = 2
    room_type = 'Double'
    grade = 4
    has_private_pool = False

@pytest.mark.django_db
def test_product_creation():
    product = ProductFactory()
    assert product.id is not None
    assert Product.objects.count() == 1

@pytest.mark.django_db
def test_building_unique_name():
    Building.objects.create(name='Building1', region='Region1')
    with pytest.raises(IntegrityError):
        Building.objects.create(name='Building1', region='Region2')

