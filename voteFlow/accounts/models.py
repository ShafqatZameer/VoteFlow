from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class CustomUser(AbstractUser):
    """Custom user model for VoteFlow with voter-specific fields"""
    full_name = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    na_no = models.CharField(max_length=20, verbose_name="NA No (National Assembly)")
    phone_number = models.CharField(max_length=20, unique=True)
    
    # Override username to use email
    username = models.CharField(max_length=150, unique=True, blank=True)
    email = models.EmailField(unique=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['full_name', 'phone_number']
    
    def save(self, *args, **kwargs):
        # Auto-generate username from email if not provided
        if not self.username:
            self.username = self.email.split('@')[0]
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.email
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
