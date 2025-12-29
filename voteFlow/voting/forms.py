from django import forms
from .models import Candidate, ElectionCategory


class CandidateForm(forms.ModelForm):
    """Form for adding/editing candidates"""
    
    class Meta:
        model = Candidate
        fields = ['category', 'name', 'party', 'photo', 'description', 'order', 'is_active']
        widgets = {
            'category': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter candidate name',
                'required': True
            }),
            'party': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter party name (optional)'
            }),
            'photo': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter candidate description (optional)',
                'rows': 3
            }),
            'order': forms.NumberInput(attrs={
                'class': 'form-control',
                'value': 0
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set default value for is_active
        if not self.instance.pk:
            self.fields['is_active'].initial = True
