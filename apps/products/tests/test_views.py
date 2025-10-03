from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from apps.accounts.models import User
from .test_models import ProductFactory

class ProductViewSetTest(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='test', password='pass', role='PRICING_MANAGER')
        self.client.force_authenticate(user=self.user)
        self.product = ProductFactory()

    def test_list_products(self):
        url = reverse('product-list')  # Assuming router names
        response = self.client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1

