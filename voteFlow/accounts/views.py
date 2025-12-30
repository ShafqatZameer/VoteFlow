from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.views.decorators.csrf import csrf_exempt
from django.db import IntegrityError
from .forms import RegistrationForm

# Create your views here.

@csrf_exempt
def register(request):
    """Handle user registration"""
    # Redirect if already logged in
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('voting:admin_dashboard')
        return redirect('home')
    
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                # Auto-login after registration
                login(request, user)
                messages.success(request, f'Welcome {user.full_name}! Your account has been created successfully.')
                return redirect('home')
            except IntegrityError:
                messages.error(request, 'This phone number is already registered. Please use a different phone number or login.')
            except Exception as e:
                messages.error(request, f'An error occurred: {str(e)}')
        else:
            # Display specific form errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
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
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        
        if not username or not password:
            messages.error(request, 'Please provide both username and password.')
            return render(request, 'accounts/signin.html')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.full_name or user.username}!')
            
            # Redirect based on user role
            if user.is_staff:
                return redirect('voting:admin_dashboard')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password. Please try again.')
    
    return render(request, 'accounts/signin.html')


def user_logout(request):
    """Handle user logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('accounts:signin')
