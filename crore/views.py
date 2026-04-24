from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from .models import Project
from .serializers import ProjectSerializer
from .permission import IsOrgAdminOrReadOnly   # ✅ missing import


class ProjectViewSet(ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsOrgAdminOrReadOnly]

    def get_queryset(self):
        # return only projects of user's organization
        organization = self.request.user.organizationuser.organization
        return Project.objects.filter(organization=organization)

    def perform_create(self, serializer):
        # attach organization automatically while creating
        organization = self.request.user.organizationuser.organization
        serializer.save(organization=organization)

   def perform_create(self,serializer )










   