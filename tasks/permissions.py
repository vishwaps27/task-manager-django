from rest_framework import permissions

class IsOwnerOrAdmin(permissions.BasePermission):
    """Custom permission: allow safe methods to anyone, but write actions only to owners or admins."""

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.user == request.user or request.user.is_staff
