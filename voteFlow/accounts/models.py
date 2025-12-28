from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class CustomUser(AbstractUser):
    """Custom user model for VoteFlow with voter-specific fields"""
    full_name = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, blank=True)
    na_no = models.CharField(max_length=20, verbose_name="NA No (National Assembly)", blank=True)
    phone_number = models.CharField(max_length=20, blank=True)
    
    # Keep email as optional
    email = models.EmailField(blank=True)
    
    # Use username as default (Django's standard way)
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']
    
    def __str__(self):
        return self.username
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
