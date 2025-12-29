from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def home(request):
    """
    Home page view - requires authentication.
    This ensures users must login before accessing the site.
    """
    return render(request, 'home.html')
