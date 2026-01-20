from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class customUser(AbstractUser):
    USER_TYPES=[
        ('seeker','Seeker'),
        ('recruiter', 'Recruiter'),
    ]
    full_name=models.CharField(max_length=100, null=True)
    user_types=models.CharField(max_length=100, null=True, choices=USER_TYPES)
    
    def __str__(self):
        return f"{self.username}-{self.user_types}"
    
class JobModel(models.Model):
    title=models.CharField(max_length=100, null=True)
    user=models.ForeignKey(customUser, null=True, max_length=100, on_delete=models.CASCADE)
    company=models.CharField(max_length=100, null=True)
    location=models.CharField(max_length=100, null=True)
    salary=models.DecimalField(max_digits=100, decimal_places=2, null=True)
    description=models.TextField(max_length=100, null=True)
    img=models.ImageField(null=True, upload_to='Media')
    created_at=models.DateField(auto_now_add=True, null=True)

    def __str__(self):
        return self.title
    
