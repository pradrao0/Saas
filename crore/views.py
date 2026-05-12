from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from django.core.cache import cache

from .models import Project
from .serializers import ProjectSerializer
from .permission import IsOrgAdminOrReadOnly


class ProjectViewSet(ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsOrgAdminOrReadOnly]

    # ---------------------------
    # GET (with Redis caching)
    # ---------------------------
    def get_queryset(self):
        organization = self.request.user.organizationuser.organization
        cache_key = f"projects_org_{organization.id}"

        cached_projects = cache.get(cache_key)
        if cached_projects:
            return cached_projects

        queryset = Project.objects.filter(
            organization=organization
        ).select_related("organization", "created_by")

        cache.set(cache_key, queryset, timeout=300)  # 5 minutes cache

        return queryset

    # ---------------------------
    # CREATE
    # ---------------------------
    def perform_create(self, serializer):
        user = self.request.user
        organization = user.organizationuser.organization

        # invalidate cache
        cache.delete(f"projects_org_{organization.id}")

        serializer.save(
            organization=organization,
            created_by=user
        )

    # ---------------------------
    # UPDATE
    # ---------------------------
    def perform_update(self, serializer):
        instance = self.get_object()

        # invalidate cache
        cache.delete(f"projects_org_{instance.organization.id}")

        serializer.save(
            organization=instance.organization,
            created_by=instance.created_by
        )

    # ---------------------------   
    # DELETE
    # ---------------------------
    def perform_destroy(self, instance):
        cache.delete(f"projects_org_{instance.organization.id}")
        instance.delete()



from .tasks import send_welcome_email

def register_user(request):
    email = request.data["email"]

    send_welcome_email.delay(email)

    return Response({"message": "User created"})