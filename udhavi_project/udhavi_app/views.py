from .models import Donor
from django.shortcuts import render

def dashboard(request):
    donors = Donor.objects.all()
    return render(request, "dashboard.html", {"donors": donors})

# Home Page
def home(request):
    return render(request, 'index.html')

# Login Page
def login_view(request):
    return render(request, 'login.html')

# Dashboard
def dashboard(request):
    return render(request, 'dashboard.html')

# Donor Page
def donor(request):
    return render(request, 'donor.html')

# Volunteer Page
def volunteer(request):
    return render(request, 'volunteer.html')

# NGO Page
def ngo(request):
    return render(request, 'ngo.html')