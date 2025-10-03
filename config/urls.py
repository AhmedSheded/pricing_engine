from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/products/', include('apps.products.urls')),
    path('api/v1/bookings/', include('apps.bookings.urls')),
    path('api/v1/pricing/', include('apps.pricing.urls')),
    path('api/v1/filters/', include('apps.filters.urls')),
    path('api/v1/users/', include('apps.accounts.urls')),
]