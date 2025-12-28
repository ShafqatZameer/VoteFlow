from django.contrib import admin
from .models import CustomUser

# Register your models here.

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ['email', 'full_name', 'city', 'na_no', 'phone_number', 'is_active', 'date_joined']
    list_filter = ['is_active', 'is_staff', 'city']
    search_fields = ['email', 'full_name', 'phone_number', 'na_no']
    ordering = ['-date_joined']
