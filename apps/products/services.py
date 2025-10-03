from .models import Product, Building, BuildingProduct

def create_product(data):
    product = Product.objects.create(**data)
    return product

# More services as needed