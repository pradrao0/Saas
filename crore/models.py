from django.db import models




class Organization(models.Model):
    name = models.CharField(max_length=100)
    creates_at = models.DateTimeField(auto_now_add=True)


def __str__(self):
    return self.name



from django.contrib.auth.models import User

class OrganizationUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    organization = models.ForeignKey(Organization,on_delete=models.CASCADE,related_name="members") 
    role = models.CharField(max_length=50,choices=[
            ("admin", "Admin"),
            ("member", "Member")
        ],
        default="member"
    )

    def __str__(self):
        return f"{self.user.username} - {self.organization.name}"

class Project(models.Model):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="projects"
    )
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    
    
    
    def __str__(self):
        return self.name
