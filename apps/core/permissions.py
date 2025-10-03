from rest_framework.permissions import BasePermission

class IsPricingManager(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'PRICING_MANAGER'