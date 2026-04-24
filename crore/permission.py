from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOrgAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        try:
            return request.user.organizationuser.role == "admin"
        except:
            return False
