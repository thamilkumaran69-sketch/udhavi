from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ('donor', 'Donor'),
        ('volunteer', 'Volunteer'),
        ('ngo', 'NGO'),
        ('admin', 'Admin'),
    ]
    mobile_number = models.CharField(max_length=15, unique=True)
    district = models.CharField(max_length=100)
    address = models.TextField()
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='donor')

    # We use username for admin, but we require name for registration fields.
    # We will use Django's first_name + last_name as full name, or add a helper property.
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username

    def __str__(self):
        return f"{self.full_name} ({self.role} - {self.mobile_number})"

class NGO(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='ngo_profile')
    organization_name = models.CharField(max_length=200)
    description = models.TextField()
    focus_area = models.CharField(max_length=100)
    is_approved = models.BooleanField(default=True)

    def __str__(self):
        return self.organization_name

class Donation(models.Model):
    CATEGORY_CHOICES = [
        ('blood', 'Blood'),
        ('food', 'Food'),
        ('clothes', 'Clothes'),
        ('medicine', 'Medicine'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='donations')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    quantity = models.IntegerField()
    unit = models.CharField(max_length=20)
    donation_date = models.DateField()
    status = models.CharField(max_length=20, default='completed')  # pending, completed
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.full_name} donated {self.quantity} {self.unit} of {self.category}"

class VolunteerActivity(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    activity_name = models.CharField(max_length=200)
    description = models.TextField()
    hours_served = models.IntegerField()
    date = models.DateField()
    status = models.CharField(max_length=20, default='completed')  # pending, completed

    def __str__(self):
        return f"{self.user.full_name} - {self.activity_name} ({self.hours_served} hrs)"

class Request(models.Model):
    CATEGORY_CHOICES = [
        ('blood', 'Blood'),
        ('food', 'Food'),
        ('clothes', 'Clothes'),
        ('medicine', 'Medicine'),
    ]
    ngo = models.ForeignKey(User, on_delete=models.CASCADE, related_name='requests')
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    quantity_needed = models.IntegerField()
    status = models.CharField(max_length=20, default='pending')  # pending, completed
    date_created = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.status}"

class OTP(models.Model):
    mobile_number = models.CharField(max_length=15)
    otp_code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"OTP for {self.mobile_number}: {self.otp_code}"