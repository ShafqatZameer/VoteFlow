from django.contrib import admin
from .models import ElectionCategory, Candidate, Vote, Ballot

# Register your models here.

@admin.register(ElectionCategory)
class ElectionCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['name']
    ordering = ['order']


@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'party', 'order', 'is_active']
    list_filter = ['category', 'is_active']
    search_fields = ['name', 'party']
    list_editable = ['order', 'is_active']
    ordering = ['category', 'order']


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ['user', 'candidate', 'category', 'voted_at']
    list_filter = ['category', 'voted_at']
    search_fields = ['user__username', 'candidate__name']
    readonly_fields = ['voted_at']
    ordering = ['-voted_at']


@admin.register(Ballot)
class BallotAdmin(admin.ModelAdmin):
    list_display = ['user', 'submitted_at', 'is_complete']
    list_filter = ['is_complete', 'submitted_at']
    search_fields = ['user__username']
    readonly_fields = ['submitted_at']
    ordering = ['-submitted_at']
