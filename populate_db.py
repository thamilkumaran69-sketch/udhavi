import os
import random
import datetime

# Setup Django Environment
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'udhavi_project.settings')
django.setup()

from django.contrib.auth import get_user_model
from udhavi_app.models import NGO, Donation, VolunteerActivity, Request, OTP

User = get_user_model()

# Helper lists for dummy data generation
DISTRICTS = ['Chennai', 'Coimbatore', 'Madurai', 'Trichy', 'Salem', 'Tirunelveli', 'Vellore', 'Erode']
DONATION_CATEGORIES = [
    ('blood', 'Blood', 'Units'),
    ('food', 'Food', 'Packs'),
    ('clothes', 'Clothes', 'Bags'),
    ('medicine', 'Medicine', 'Boxes')
]
VOLUNTEER_ACTIVITIES = [
    ("Blood Donation Camp Coordinator", "Assisted doctors, managed registrations, and guided donors.", "blood"),
    ("Food Drive Distributor", "Served hot meals to underprivileged children and families.", "food"),
    ("Disaster Mitigation Camp Helper", "Distributed shelter items and safety kits during heavy rain warnings.", "clothes"),
    ("Medicine Sorting Campaign", "Verified expiry dates and sorted essential medicines for village clinics.", "medicine"),
    ("Youth Health Awareness Program", "Conducted public awareness campaign on water-borne diseases.", "medicine"),
]
NGO_NAMES = [
    "Helping Hands Foundation", "Caring Souls NGO", "Grace Welfare Trust",
    "Apex Charity Association", "Peace Humanitarian Trust", "Rise & Shine Relief",
    "Evergreen Eco Foundation", "New Hope Charitable Trust", "Golden Heart Foundation",
    "Mother Teresa Relief Association"
]
REQUESTS_POOL = [
    ("Emergency A+ Blood Units Needed", "We need A+ blood units urgently for emergency cases at public hospitals.", "blood"),
    ("Food Provision Packs for Orphanage", "Providing basic dry ration food packs for 100 kids for the next month.", "food"),
    ("Winter Sweaters & Blankets Collection", "Distributing warm winter clothes for homeless individuals near railway shelters.", "clothes"),
    ("Essential Paracetamol & First-Aid Supplies", "Collecting basic medications for remote tribal areas of Western Ghats.", "medicine"),
    ("Safe Drinking Water Cans Support", "Urgent request for pure drinking water supply cans during summer sanitation camp.", "food"),
]

def seed_db():
    print("Clearing existing data...")
    Donation.objects.all().delete()
    VolunteerActivity.objects.all().delete()
    Request.objects.all().delete()
    NGO.objects.all().delete()
    OTP.objects.all().delete()
    # Delete all non-admin users
    User.objects.exclude(username='Admin').delete()

    print("Creating Admin User...")
    if not User.objects.filter(username='Admin').exists():
        admin_user = User.objects.create_superuser(
            username='Admin',
            email='admin@udhavi.org',
            password='Admin@123',
            mobile_number='0000000000',
            role='admin',
            district='Chennai',
            address='Udhavi HQ Office, Mount Road, Chennai'
        )
        print("Admin user created successfully!")
    else:
        admin_user = User.objects.get(username='Admin')
        admin_user.set_password('Admin@123')
        admin_user.save()

    print("Creating 25 Donors...")
    donors = []
    first_names = ["Arun", "Bala", "Chandru", "Divya", "Elango", "Fathima", "Ganesh", "Hari", "Indu", "John", "Karthik", "Latha", "Mani", "Nisha", "Oviya", "Prakash", "Qadir", "Ramesh", "Siva", "Thamil", "Usha", "Vijay", "William", "Xavier", "Yuvraj"]
    last_names = ["Kumar", "Rajan", "Sekar", "Devi", "Prasad", "Begum", "Moorthy", "Krishnan", "Priya", "Peter", "Selvam", "Sundar", "Vel", "Nandhini", "Chidambaram", "Raj", "Khan", "Nath", "Pandi", "Selvan", "Rani", "Balan", "Paul", "Fernandez", "Singh"]

    for i in range(25):
        name = f"{first_names[i]} {last_names[i]}"
        phone = f"98765432{i+1:02d}"
        user = User.objects.create(
            username=phone,
            first_name=first_names[i],
            last_name=last_names[i],
            email=f"{first_names[i].lower()}@donor.udhavi.org",
            mobile_number=phone,
            district=random.choice(DISTRICTS),
            address=f"Street No {i+1}, District Colony area",
            role='donor'
        )
        user.set_unusable_password()
        user.save()
        donors.append(user)

    print("Creating 20 Volunteers...")
    volunteers = []
    v_first_names = ["Priya", "Rahul", "Sandeep", "Tanvi", "Uday", "Varshini", "Wasim", "Yasmin", "Zakir", "Ajay", "Deepak", "Geetha", "Jaya", "Kavin", "Meena", "Naveen", "Preethi", "Ranjith", "Sanjay", "Vidya"]
    v_last_names = ["Mani", "Sharma", "Nair", "Patel", "Kiran", "Dharshini", "Akram", "Bano", "Ali", "Sen", "Gupta", "Raman", "Shree", "Karthikey", "Kumari", "Dinesh", "Suresh", "Kumar", "Raju", "Vasan"]

    for i in range(20):
        phone = f"98765433{i+1:02d}"
        user = User.objects.create(
            username=phone,
            first_name=v_first_names[i],
            last_name=v_last_names[i],
            email=f"{v_first_names[i].lower()}@volunteer.udhavi.org",
            mobile_number=phone,
            district=random.choice(DISTRICTS),
            address=f"Apartment {i+10}, Volunteer street, Ward 4",
            role='volunteer'
        )
        user.set_unusable_password()
        user.save()
        volunteers.append(user)

    print("Creating 10 NGOs...")
    ngos = []
    for i in range(10):
        phone = f"98765434{i+1:02d}"
        user = User.objects.create(
            username=phone,
            first_name=NGO_NAMES[i].split(" ")[0],
            last_name="NGO",
            email=f"contact@{NGO_NAMES[i].lower().replace(' ', '')}.org",
            mobile_number=phone,
            district=random.choice(DISTRICTS),
            address=f"Suite {100+i}, NGO Tower Complex, Mount Road",
            role='ngo'
        )
        user.set_unusable_password()
        user.save()
        
        NGO.objects.create(
            user=user,
            organization_name=NGO_NAMES[i],
            description=f"We are registered NGO {NGO_NAMES[i]} in Tamil Nadu. Commited to sustainable development and disaster relief audits.",
            focus_area=random.choice(["Health", "Education", "Disaster Relief", "Poverty Alleviation"])
        )
        ngos.append(user)

    print("Creating 120 Donations...")
    start_date = datetime.date(2026, 1, 1)
    end_date = datetime.date(2026, 7, 9)
    delta_days = (end_date - start_date).days

    for i in range(120):
        donor = random.choice(donors)
        cat_info = random.choice(DONATION_CATEGORIES) # category, name, unit
        random_days = random.randint(0, delta_days)
        don_date = start_date + datetime.timedelta(days=random_days)
        
        Donation.objects.create(
            user=donor,
            category=cat_info[0],
            quantity=random.randint(1, 10) if cat_info[0] == 'blood' else random.randint(10, 100),
            unit=cat_info[2],
            donation_date=don_date,
            status='completed',
            description=f"Direct relief donation support contribution on {don_date}."
        )

    print("Creating 60 Volunteer Activities...")
    for i in range(60):
        volunteer = random.choice(volunteers)
        activity_info = random.choice(VOLUNTEER_ACTIVITIES)
        random_days = random.randint(0, delta_days)
        act_date = start_date + datetime.timedelta(days=random_days)

        VolunteerActivity.objects.create(
            user=volunteer,
            activity_name=activity_info[0],
            description=activity_info[1],
            hours_served=random.randint(2, 12),
            date=act_date,
            status='completed'
        )

    print("Creating 35 Requests...")
    for i in range(35):
        ngo = random.choice(ngos)
        req_info = random.choice(REQUESTS_POOL)
        
        Request.objects.create(
            ngo=ngo,
            title=req_info[0],
            description=req_info[1],
            category=req_info[2],
            quantity_needed=random.randint(20, 200),
            status=random.choice(['pending', 'completed'])
        )

    print("Database seeding completed successfully!")

if __name__ == '__main__':
    seed_db()
