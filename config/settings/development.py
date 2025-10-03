from .base import *

DEBUG = True

ALLOWED_HOSTS = ['*']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'hotel_pricing',
        'USER': 'hotel_user',
        'PASSWORD': 'hotel_pass',
        'HOST': 'db',
        'PORT': '5432',
    }
}