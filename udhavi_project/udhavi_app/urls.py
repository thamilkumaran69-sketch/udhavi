from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('donor/', views.donor, name='donor'),
    path('volunteer/', views.volunteer, name='volunteer'),
    path('ngo/', views.ngo, name='ngo'),
]