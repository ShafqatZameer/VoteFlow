from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class RegistrationForm(UserCreationForm):
    """Registration form for new users"""
    full_name = forms.CharField(
        max_length=255,
        widget=forms.TextInput(attrs={
            'placeholder': 'Full Name',
            'class': 'form-input'
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'placeholder': 'Email Address',
            'class': 'form-input'
        })
    )
    city = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'City',
            'class': 'form-input'
        })
    )
    na_no = forms.CharField(
        max_length=20,
        label="NA No (National Assembly)",
        widget=forms.TextInput(attrs={
            'placeholder': 'NA No. (Assembly Number)',
            'class': 'form-input'
        })
    )
    phone_number = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            'placeholder': 'Phone Number',
            'class': 'form-input'
        }),
        help_text='Fill this as per your voter ID card'
    )
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Strong',
            'class': 'form-input'
        })
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Strong',
            'class': 'form-input'
        })
    )
    
    class Meta:
        model = CustomUser
        fields = ['full_name', 'email', 'city', 'na_no', 'phone_number', 'password1', 'password2']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        # Auto-generate username from phone number (unique identifier)
        user.username = self.cleaned_data['phone_number'].replace(' ', '').replace('-', '')
        user.full_name = self.cleaned_data['full_name']
        user.email = self.cleaned_data['email']
        user.city = self.cleaned_data['city']
        user.na_no = self.cleaned_data['na_no']
        user.phone_number = self.cleaned_data['phone_number']
        if commit:
            user.save()
        return user
