import django_filters
from .models import Product

class ProductFilter(django_filters.FilterSet):
    arrival_date = django_filters.DateFilter()
    room_type = django_filters.CharFilter(lookup_expr='iexact')
    number_of_beds = django_filters.NumberFilter()
    grade = django_filters.NumberFilter()
    has_private_pool = django_filters.BooleanFilter()

    class Meta:
        model = Product
        fields = ['arrival_date', 'room_type', 'number_of_beds', 'grade', 'has_private_pool']