# உதவி | Udhavi - Full Stack MVP Web Application

Udhavi is a complete Full Stack MVP web application built using **Python Django**, **SQLite**, and **Vanilla CSS** (no Bootstrap). It serves as a secure digital bridge between donors, volunteers, and NGOs in Tamil Nadu.

---

## Tech Stack
* **Frontend**: HTML5, Vanilla CSS3 (Orange & Dark Blue premium theme), Vanilla JavaScript, Chart.js, Font Awesome.
* **Backend**: Python Django.
* **Database**: SQLite.
* **Authentication**: Django sessions with mobile number mock OTP logins and Admin credentials.

---

## Getting Started

Follow these steps to run the application directly inside VS Code:

### 1. Install Dependencies
Ensure you have Python 3.x installed and install Django:
```bash
pip install django
```

### 2. Generate and Run Database Migrations
Create the SQLite database and generate the schema for the custom models:
```bash
python manage.py makemigrations udhavi_app
python manage.py migrate
```

### 3. Seed Database with Dummy Data
Run the custom seeder script to populate the database with realistic sample records (25 Donors, 20 Volunteers, 10 NGOs, 120 Donations, 60 Volunteer Activities, and 35 Requests):
```bash
python populate_db.py
```

### 4. Start the Django Server
Launch the development server:
```bash
python manage.py runserver
```
Open your browser and navigate to **http://127.0.0.1:8000/**.

---

## Authentication Credentials

### 1. System Admin Access
* **Username**: `Admin`
* **Password**: `Admin@123`
* *Allows access to the monthly analytics dashboards, full user list, user search by mobile number, and full CRUD operations (add, edit, delete users).*

### 2. Donor / Volunteer / NGO Access
Use any of the seeded phone numbers from the list below, click **Send OTP**, and type **any 6-digit number** to log in:
* **NGO Admin login**: `9876543401` to `9876543410`
* **Volunteer login**: `9876543301` to `9876543320`
* **Donor login**: `9876543201` to `9876543225`
