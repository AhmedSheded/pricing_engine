from django.db import models
from apps.core.models import BaseModel

class Product(BaseModel):
    room_name = models.CharField(max_length=255)
    arrival_date = models.DateField(db_index=True)
    number_of_beds = models.IntegerField(db_index=True)
    room_type = models.CharField(max_length=100, db_index=True)
    grade = models.IntegerField(db_index=True)
    has_private_pool = models.BooleanField(default=False, db_index=True)

    class Meta:
        indexes = [
            models.Index(fields=['arrival_date', 'room_type', 'number_of_beds', 'grade', 'has_private_pool'], name='idx_product_clustering'),
            models.Index(fields=['arrival_date'], name='idx_arrival_date'),
        ]

class Building(BaseModel):
    name = models.CharField(max_length=255, unique=True)
    region = models.CharField(max_length=100, db_index=True)

class BuildingProduct(BaseModel):
    building = models.ForeignKey(Building, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('building', 'product')