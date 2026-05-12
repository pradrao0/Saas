from rest_framework.permissions import BasePermission


class IsOrgAdminOrReadOnly(BasePermission):

    def has_permission(self, request, view):
        # READ methods
        if request.method == "GET":
            return True
        if request.method == "HEAD":
            return True
        if request.method == "OPTIONS":
            return True

        # WRITE methods → only admin
        if request.user.organizationuser.role == "admin":
            return True

        return False

    def has_object_permission(self, request, view, obj):
        # READ methods
        if request.method == "GET":
            return True
        if request.method == "HEAD":
            return True
        if request.method == "OPTIONS":
            return True

        # WRITE methods → same organization + admin
        if obj.organization == request.user.organizationuser.organization:
            if request.user.organizationuser.role == "admin":
                return True

        return False