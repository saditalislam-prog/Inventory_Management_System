from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsManagerOrReadOnly(BasePermission):
    message = "Only a manager or admin can modify this resource."

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        if not request.user.is_authenticated:
            return False
        return (
            getattr(request.user, "is_manager", False)
            or request.user.is_staff
            or request.user.is_superuser
        )
