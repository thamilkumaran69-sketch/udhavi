from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, NGO, Donation, VolunteerActivity, Request, OTP

class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['username', 'first_name', 'last_name', 'email', 'mobile_number', 'role', 'district']
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('mobile_number', 'district', 'address', 'role')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('mobile_number', 'district', 'address', 'role')}),
    )

admin.site.register(User, CustomUserAdmin)
admin.site.register(NGO)
admin.site.register(Donation)
admin.site.register(VolunteerActivity)
admin.site.register(Request)
admin.site.register(OTP)
