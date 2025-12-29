from django.urls import path
from . import views

app_name = 'voting'

urlpatterns = [
    path('ballot/', views.ballot, name='ballot'),
    path('thank-you/', views.thank_you, name='thank_you'),
]
