from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Sum, Count
from django.views.decorators.csrf import csrf_exempt
import json
import datetime
from .models import User, NGO, Donation, VolunteerActivity, Request, OTP
from .forms import UserForm, DonationForm, VolunteerActivityForm, RequestForm

# Helper to get dashboard URL based on user role
def get_role_redirect_url(role):
    if role == 'admin':
        return '/admin-dashboard/'
    elif role == 'ngo':
        return '/ngo-dashboard/'
    elif role == 'volunteer':
        return '/volunteer-dashboard/'
    elif role == 'donor':
        return '/donor-dashboard/'
    return '/login/'

# Root URL redirect
def root_redirect(request):
    user_role = request.session.get('user_role')
    if not user_role:
        return redirect('/login/')
    return redirect(get_role_redirect_url(user_role))

# Landing Page
def landing_view(request):
    # Context stats
    total_users = User.objects.count()
    total_donations = Donation.objects.count()
    total_volunteers = User.objects.filter(role='volunteer').count()
    
    return render(request, 'index.html', {
        'total_users': total_users,
        'total_donations': total_donations,
        'total_volunteers': total_volunteers
    })

# Login & Registration View
def login_view(request):
    user_role = request.session.get('user_role')
    if user_role:
        return redirect(get_role_redirect_url(user_role))
        
    return render(request, 'login.html')

# --- AUTHENTICATION API ENDPOINTS ---

@csrf_exempt
def api_send_otp(request):
    if request.method != 'POST':
        return JsonResponse({"success": False, "message": "Invalid method"}, status=400)
    
    try:
        data = json.loads(request.body)
        phone = data.get('phone_number')
        role = data.get('role')
        
        if not phone or len(phone) < 10:
            return JsonResponse({"success": False, "message": "Please enter a valid 10-digit mobile number."})
            
        try:
            user = User.objects.get(mobile_number=phone)
            if user.role != role:
                return JsonResponse({"success": False, "message": f"This number is registered as a {user.get_role_display()}, not a {role}."})
            
            # Send fake OTP
            otp_code = "123456" # Default demo OTP
            OTP.objects.create(mobile_number=phone, otp_code=otp_code)
            return JsonResponse({"success": True, "message": "OTP sent successfully!"})
            
        except UserProfile.DoesNotExist:
            return JsonResponse({"success": False, "message": "Mobile number is not registered. Please sign up."})
        except User.DoesNotExist:
            return JsonResponse({"success": False, "message": "Mobile number is not registered. Please sign up."})
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=500)

@csrf_exempt
def api_verify_otp(request):
    if request.method != 'POST':
        return JsonResponse({"success": False, "message": "Invalid method"}, status=400)
        
    try:
        data = json.loads(request.body)
        phone = data.get('phone_number')
        otp = data.get('otp')
        
        if not phone or not otp or len(otp) != 6:
            return JsonResponse({"success": False, "message": "Please enter a 6-digit OTP."})
            
        # As per requirement: "OTP screen should accept ANY 6-digit number and allow login."
        try:
            user = User.objects.get(mobile_number=phone)
            
            # Log user in (set session)
            request.session['user_id'] = user.id
            request.session['user_role'] = user.role
            request.session['user_name'] = user.full_name
            request.session['user_mobile'] = user.mobile_number
            
            return JsonResponse({"success": True, "role": user.role})
        except User.DoesNotExist:
            return JsonResponse({"success": False, "message": "User not found."})
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=500)

@csrf_exempt
def api_admin_login(request):
    if request.method != 'POST':
        return JsonResponse({"success": False, "message": "Invalid method"}, status=400)
        
    try:
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')
        
        if username == 'Admin' and password == 'Admin@123':
            # Set admin session
            request.session['user_id'] = 'admin'
            request.session['user_role'] = 'admin'
            request.session['user_name'] = 'System Admin'
            request.session['user_mobile'] = '0000000000'
            return JsonResponse({"success": True, "role": "admin"})
        else:
            return JsonResponse({"success": False, "message": "Invalid Admin credentials."})
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=500)

@csrf_exempt
def api_signup(request):
    if request.method != 'POST':
        return JsonResponse({"success": False, "message": "Invalid method"}, status=400)
        
    try:
        data = json.loads(request.body)
        name = data.get('name')
        mobile = data.get('phone_number')
        email = data.get('email', '')
        district = data.get('district')
        address = data.get('address')
        role = data.get('role')
        
        if not name or not mobile or not district or not address or not role:
            return JsonResponse({"success": False, "message": "All fields except email are required."})
            
        if User.objects.filter(mobile_number=mobile).exists():
            return JsonResponse({"success": False, "message": "This mobile number is already registered."})
            
        # Split name into first and last name
        names = name.split(' ', 1)
        first_name = names[0]
        last_name = names[1] if len(names) > 1 else ''
        
        # Create user
        user = User.objects.create(
            username=mobile,
            first_name=first_name,
            last_name=last_name,
            email=email,
            mobile_number=mobile,
            district=district,
            address=address,
            role=role
        )
        user.set_unusable_password()
        user.save()
        
        if role == 'ngo':
            NGO.objects.create(
                user=user,
                organization_name=f"{name} NGO",
                description="We are dedicated to humanitarian aid and disaster relief.",
                focus_area="Community Support"
            )
            
        return JsonResponse({"success": True, "message": "Account created successfully!"})
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=500)

def logout_view(request):
    request.session.flush()
    return redirect('/login/')

# --- ROLE DASHBOARDS ---

# Donor Dashboard
def donor_dashboard(request):
    user_id = request.session.get('user_id')
    user_role = request.session.get('user_role')
    
    if user_role != 'donor' and user_role != 'admin':
        return redirect(root_redirect)
        
    user = get_object_or_404(User, id=user_id) if user_id != 'admin' else User.objects.filter(role='donor').first()
    
    # Handle Donation Submission
    if request.method == 'POST':
        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.user = user
            donation.donation_date = datetime.date.today()
            donation.status = 'completed'
            donation.save()
            messages.success(request, "Thank you for your generous donation!")
            return redirect('/donor-dashboard/')
    else:
        form = DonationForm()
        
    # Stats
    donations = Donation.objects.filter(user=user).order_counts_by_date = Donation.objects.filter(user=user).order_by('-donation_date')
    total_donations = donations.count()
    blood_units = donations.filter(category='blood').aggregate(Sum('quantity'))['quantity__sum'] or 0
    last_donation_obj = donations.first()
    last_donation = last_donation_obj.donation_date.strftime('%d-%m-%Y') if last_donation_obj else 'None yet'
    
    return render(request, 'donor.html', {
        'user_profile': user,
        'form': form,
        'donations': donations[:10],
        'total_donations': total_donations,
        'blood_units': blood_units,
        'last_donation': last_donation
    })

# Volunteer Dashboard
def volunteer_dashboard(request):
    user_id = request.session.get('user_id')
    user_role = request.session.get('user_role')
    
    if user_role != 'volunteer' and user_role != 'admin':
        return redirect(root_redirect)
        
    user = get_object_or_404(User, id=user_id) if user_id != 'admin' else User.objects.filter(role='volunteer').first()
    
    # Handle Activity Submission
    if request.method == 'POST':
        form = VolunteerActivityForm(request.POST)
        if form.is_valid():
            activity = form.save(commit=False)
            activity.user = user
            activity.save()
            messages.success(request, "Activity logged successfully!")
            return redirect('/volunteer-dashboard/')
    else:
        form = VolunteerActivityForm()
        
    activities = VolunteerActivity.objects.filter(user=user).order_by('-date')
    hours_served = activities.aggregate(Sum('hours_served'))['hours_served__sum'] or 0
    camps_count = activities.filter(activity_name__icontains='camp').count()
    programs_count = activities.exclude(activity_name__icontains='camp').count()
    certificates = int(hours_served / 10)
    
    # NGO requests assigned/available
    ngo_requests = Request.objects.filter(status='pending')[:5]
    
    return render(request, 'volunteer.html', {
        'user_profile': user,
        'form': form,
        'activities': activities[:10],
        'hours_served': hours_served,
        'camps_count': camps_count,
        'programs_count': programs_count,
        'certificates': certificates,
        'ngo_requests': ngo_requests
    })

# NGO Dashboard
def ngo_dashboard(request):
    user_id = request.session.get('user_id')
    user_role = request.session.get('user_role')
    
    if user_role != 'ngo' and user_role != 'admin':
        return redirect(root_redirect)
        
    user = get_object_or_404(User, id=user_id) if user_id != 'admin' else User.objects.filter(role='ngo').first()
    
    # Handle Request Submission
    if request.method == 'POST':
        form = RequestForm(request.POST)
        if form.is_valid():
            ngo_request = form.save(commit=False)
            ngo_request.ngo = user
            ngo_request.save()
            messages.success(request, "NGO Support request created successfully!")
            return redirect('/ngo-dashboard/')
    else:
        form = RequestForm()
        
    ngo_requests = Request.objects.filter(ngo=user).order_by('-date_created')
    pending_count = ngo_requests.filter(status='pending').count()
    completed_count = ngo_requests.filter(status='completed').count()
    volunteers = User.objects.filter(role='volunteer')[:5]
    
    return render(request, 'ngo.html', {
        'user_profile': user,
        'form': form,
        'ngo_requests': ngo_requests[:10],
        'pending_count': pending_count,
        'completed_count': completed_count,
        'volunteers': volunteers
    })

# --- ADMIN PANEL & CRUD ---

def admin_dashboard(request):
    user_role = request.session.get('user_role')
    if user_role != 'admin':
        return redirect(root_redirect)
        
    # Search Query
    search_query = request.GET.get('search', '')
    if search_query:
        users = User.objects.filter(mobile_number__contains=search_query)
    else:
        users = User.objects.all()
        
    # Display cards metrics
    total_users = User.objects.count()
    total_donors = User.objects.filter(role='donor').count()
    total_volunteers = User.objects.filter(role='volunteer').count()
    total_ngos = User.objects.filter(role='ngo').count()
    total_donations = Donation.objects.count()
    total_blood_units = Donation.objects.filter(category='blood').aggregate(Sum('quantity'))['quantity__sum'] or 0
    pending_requests = Request.objects.filter(status='pending').count()
    completed_requests = Request.objects.filter(status='completed').count()
    
    # Lists
    donations = Donation.objects.all().order_by('-donation_date')[:10]
    activities = VolunteerActivity.objects.all().order_by('-date')[:10]
    ngo_requests = Request.objects.all().order_by('-date_created')[:10]
    
    # Chart Data: Users by Role
    role_chart_labels = ['Donors', 'Volunteers', 'NGOs']
    role_chart_data = [total_donors, total_volunteers, total_ngos]
    
    # Chart Data: Donation Categories
    cat_chart_labels = ['Blood', 'Food', 'Clothes', 'Medicine']
    cat_chart_data = [
        Donation.objects.filter(category='blood').count(),
        Donation.objects.filter(category='food').count(),
        Donation.objects.filter(category='clothes').count(),
        Donation.objects.filter(category='medicine').count(),
    ]
    
    # Chart Data: Monthly Donations
    # Dummy representation for current year
    monthly_labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    monthly_data = []
    current_year = datetime.date.today().year
    for m in range(1, 13):
        cnt = Donation.objects.filter(donation_date__year=current_year, donation_date__month=m).count()
        monthly_data.append(cnt)
        
    return render(request, 'dashboard.html', {
        'users': users,
        'total_users': total_users,
        'total_donors': total_donors,
        'total_volunteers': total_volunteers,
        'total_ngos': total_ngos,
        'total_donations': total_donations,
        'total_blood_units': total_blood_units,
        'pending_requests': pending_requests,
        'completed_requests': completed_requests,
        'donations': donations,
        'activities': activities,
        'ngo_requests': ngo_requests,
        'role_chart_labels': json.dumps(role_chart_labels),
        'role_chart_data': json.dumps(role_chart_data),
        'cat_chart_labels': json.dumps(cat_chart_labels),
        'cat_chart_data': json.dumps(cat_chart_data),
        'monthly_labels': json.dumps(monthly_labels),
        'monthly_data': json.dumps(monthly_data),
        'search_query': search_query
    })

# CRUD: Create User
def admin_user_create(request):
    user_role = request.session.get('user_role')
    if user_role != 'admin':
        return redirect(root_redirect)
        
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_unusable_password()
            user.save()
            
            if user.role == 'ngo':
                NGO.objects.create(
                    user=user,
                    organization_name=f"{user.first_name} NGO",
                    focus_area="Support"
                )
            messages.success(request, f"User {user.full_name} created successfully!")
            return redirect('/admin-dashboard/')
    else:
        form = UserForm()
        
    return render(request, 'admin_user_form.html', {'form': form, 'title': 'Create User'})

# CRUD: Update User
def admin_user_update(request, pk):
    user_role = request.session.get('user_role')
    if user_role != 'admin':
        return redirect(root_redirect)
        
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, f"User {user.full_name} updated successfully!")
            return redirect('/admin-dashboard/')
    else:
        form = UserForm(instance=user)
        
    return render(request, 'admin_user_form.html', {'form': form, 'title': 'Edit User', 'user_obj': user})

# CRUD: Delete User
def admin_user_delete(request, pk):
    user_role = request.session.get('user_role')
    if user_role != 'admin':
        return redirect(root_redirect)
        
    user = get_object_or_404(User, pk=pk)
    user.delete()
    messages.success(request, "User deleted successfully!")
    return redirect('/admin-dashboard/')