from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('analyst', 'Analyst'),
        ('viewer', 'Viewer'),
    )

    role = models.CharField(max_length = 10, choices = ROLE_CHOICES, default = 'viewer')
    status = models.CharField(max_length = 10, default = 'active')

    def __strt__(self):
        return self.username