from django.db import models
from django.conf import settings
from django.utils import timezone

# Create your models here.

class ElectionCategory(models.Model):
    """Categories for different types of elections"""
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name_plural = "Election Categories"
        ordering = ['order']
    
    def __str__(self):
        return self.name


class Candidate(models.Model):
    """Candidates for elections"""
    category = models.ForeignKey(ElectionCategory, on_delete=models.CASCADE, related_name='candidates')
    name = models.CharField(max_length=200)
    party = models.CharField(max_length=200, blank=True)
    photo = models.ImageField(upload_to='candidates/', blank=True, null=True)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.category.name}"


class Vote(models.Model):
    """Record of votes cast"""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='votes')
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name='votes_received')
    category = models.ForeignKey(ElectionCategory, on_delete=models.CASCADE)
    voted_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        unique_together = ['user', 'category']
        ordering = ['-voted_at']
    
    def __str__(self):
        return f"{self.user.username} voted for {self.candidate.name}"


class Ballot(models.Model):
    """Complete ballot submission"""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='ballot')
    submitted_at = models.DateTimeField(default=timezone.now)
    is_complete = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Ballot for {self.user.username} - {'Complete' if self.is_complete else 'Incomplete'}"
