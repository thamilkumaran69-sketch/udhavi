from django import forms
from .models import User, Donation, VolunteerActivity, Request

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'mobile_number', 'district', 'address', 'role']
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Username (for Admin / login)'}),
            'first_name': forms.TextInput(attrs={'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Email Address (optional)'}),
            'mobile_number': forms.TextInput(attrs={'placeholder': 'Mobile Number'}),
            'district': forms.TextInput(attrs={'placeholder': 'District'}),
            'address': forms.Textarea(attrs={'placeholder': 'Address', 'rows': 3}),
            'role': forms.Select(),
        }

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ['category', 'quantity', 'unit', 'description']
        widgets = {
            'category': forms.Select(),
            'quantity': forms.NumberInput(attrs={'placeholder': 'Quantity'}),
            'unit': forms.TextInput(attrs={'placeholder': 'Unit (e.g., Units, Bags, Kg)'}),
            'description': forms.Textarea(attrs={'placeholder': 'Additional Details (optional)', 'rows': 2}),
        }

class VolunteerActivityForm(forms.ModelForm):
    class Meta:
        model = VolunteerActivity
        fields = ['activity_name', 'description', 'hours_served', 'date', 'status']
        widgets = {
            'activity_name': forms.TextInput(attrs={'placeholder': 'Activity Name'}),
            'description': forms.Textarea(attrs={'placeholder': 'Description', 'rows': 2}),
            'hours_served': forms.NumberInput(attrs={'placeholder': 'Hours Served'}),
            'date': forms.DateInput(attrs={'type': 'date'}),
            'status': forms.Select(choices=[('pending', 'Pending'), ('completed', 'Completed')]),
        }

class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['title', 'description', 'category', 'quantity_needed', 'status']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Request Title'}),
            'description': forms.Textarea(attrs={'placeholder': 'Describe what is needed...', 'rows': 3}),
            'category': forms.Select(),
            'quantity_needed': forms.NumberInput(attrs={'placeholder': 'Quantity Needed'}),
            'status': forms.Select(choices=[('pending', 'Pending'), ('completed', 'Completed')]),
        }
