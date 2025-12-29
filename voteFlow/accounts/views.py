from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.views.decorators.csrf import csrf_exempt
from .forms import RegistrationForm

# Create your views here.

@csrf_exempt
def register(request):
    """Handle user registration"""
    # Redirect if already logged in
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Don't auto-login, redirect to login page
            messages.success(request, 'Account created successfully! Please login to continue.')
            return redirect('accounts:signin')  # Redirect to login page
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = RegistrationForm()
    
    return render(request, 'accounts/register.html', {'form': form})

@csrf_exempt
def signin(request):
    """Handle user sign in"""
    # Redirect if already logged in
    if request.user.is_authenticated:
        # Redirect based on user role
        if request.user.is_staff:
            return redirect('voting:admin_dashboard')
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.get_full_name() or user.username}!')
            
            # Redirect based on user role
            if user.is_staff:
                return redirect('voting:admin_dashboard')
            return redirect('home')  # Redirect to /home
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'accounts/signin.html')


def user_logout(request):
    """Handle user logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('accounts:signin')
