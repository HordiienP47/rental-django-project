from django.contrib.auth.models import AbstractUser
from django.db import models



class User(AbstractUser):
    class Role(models.TextChoices):
        TENANT = 'tenant', 'Tenant'  # жилец
        HOST = 'host', 'Host'

    role = models.CharField(
        max_length=10,
        choices=Role.choices,
        default=Role.TENANT
    )

    def __str__(self):
        return f"{self.username} ({self.role})"