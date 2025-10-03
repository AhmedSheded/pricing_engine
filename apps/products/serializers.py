from rest_framework import serializers
from .models import Product, Building, BuildingProduct

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class BuildingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Building
        fields = '__all__'

class BuildingProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = BuildingProduct
        fields = '__all__'