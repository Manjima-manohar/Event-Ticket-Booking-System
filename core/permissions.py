from rest_framework import permissions

class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Allow GET (read-only) for any authenticated user,
    but restrict POST/PUT/PATCH/DELETE to admins only.
    """
    def has_permission(self, request, view):
        # Anyone logged in can view events
        if request.method in permissions.SAFE_METHODS:  # GET, HEAD, OPTIONS
            return request.user and request.user.is_authenticated
        # Only admins can modify
        return request.user and request.user.is_staff
