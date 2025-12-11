from django.contrib.auth.models import AbstractUser
from django.db import models

class UserQuestion(models.Model):
    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    question = models.TextField()
    file = models.FileField(upload_to='uploads/')
    created_at = models.DateTimeField(auto_now_add=True)  # Поле для даты создания

    def __str__(self):
        return self.full_name

class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True, null=True)

