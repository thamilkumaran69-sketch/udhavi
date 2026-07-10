from django.urls import path
from . import views

urlpatterns = [
    path('', views.root_redirect, name='root'),
    path('landing/', views.landing_view, name='landing'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Dashboards
    path('donor-dashboard/', views.donor_dashboard, name='donor_dashboard'),
    path('volunteer-dashboard/', views.volunteer_dashboard, name='volunteer_dashboard'),
    path('ngo-dashboard/', views.ngo_dashboard, name='ngo_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    
    # Admin CRUD
    path('admin-dashboard/user/create/', views.admin_user_create, name='admin_user_create'),
    path('admin-dashboard/user/edit/<int:pk>/', views.admin_user_update, name='admin_user_update'),
    path('admin-dashboard/user/delete/<int:pk>/', views.admin_user_delete, name='admin_user_delete'),
    
    # Authentication API endpoints
    path('api/send-otp/', views.api_send_otp, name='api_send_otp'),
    path('api/verify-otp/', views.api_verify_otp, name='api_verify_otp'),
    path('api/admin-login/', views.api_admin_login, name='api_admin_login'),
    path('api/signup/', views.api_signup, name='api_signup'),
]