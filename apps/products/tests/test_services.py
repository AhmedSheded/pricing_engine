import pytest
from apps.products.services import create_product

@pytest.mark.django_db
def test_create_product():
    data = {
        'room_name': 'New Room',
        'arrival_date': '2025-06-01',
        'number_of_beds': 3,
        'room_type': 'Suite',
        'grade': 5,
        'has_private_pool': True,
    }
    product = create_product(data)
    assert product.room_name == 'New Room'