from django.urls import path
from . import views, admin_views

app_name = 'voting'

urlpatterns = [
    # Public voting URLs
    path('ballot/', views.ballot, name='ballot'),
    path('thank-you/', views.thank_you, name='thank_you'),
    
    # Admin URLs
    path('admin/dashboard/', admin_views.admin_dashboard, name='admin_dashboard'),
    path('admin/candidates/', admin_views.admin_candidates, name='admin_candidates'),
    path('admin/candidates/<int:candidate_id>/edit/', admin_views.admin_candidate_edit, name='admin_candidate_edit'),
    path('admin/candidates/<int:candidate_id>/delete/', admin_views.admin_candidate_delete, name='admin_candidate_delete'),
    path('admin/results/', admin_views.admin_results, name='admin_results'),
    path('admin/vote-summary/', admin_views.admin_vote_summary, name='admin_vote_summary'),
]
