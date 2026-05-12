from rest_framework import serializers
from .models import Organization, OrganizationUser, Project, ProjectMember


# ---------------------------
# Organization Serializer
# ---------------------------
class OrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = ["id", "name", "created_at"]


# ---------------------------
# Organization User Serializer
# ---------------------------
class OrganizationUserSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()

    class Meta:
        model = OrganizationUser
        fields = ["id", "user", "role", "joined_at"]


# ---------------------------
# Project Member Serializer
# ---------------------------
class ProjectMemberSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()

    class Meta:
        model = ProjectMember
        fields = ["id", "user", "role", "joined_at"]


# ---------------------------
# Project Serializer
# ---------------------------
class ProjectSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)
    members = ProjectMemberSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            "id",
            "name",
            "organization",
            "created_by",
            "members",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_by", "created_at", "updated_at", "organization"]

    def validate(self, data):
        organization = data.get("organization")
        name = data.get("name")

        if not organization:
            raise serializers.ValidationError("Organization is required.")

        # only check during CREATE (not update)
        if not self.instance:
            if Project.objects.filter(
                name=name,
                organization=organization
            ).exists():
                raise serializers.ValidationError(
                    "Project with this name already exists in this organization."
                )

        return data