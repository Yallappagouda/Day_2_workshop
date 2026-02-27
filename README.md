🔗 Day_2_workshop – ClinicCare Django Project

You can directly copy this into your README.md file.

📄 README.md Content
# 🏥 ClinicCare – Django Appointment Booking System  

A full-stack Django web application built during **Day 2 of the Django Workshop at AIT College, Chikkamagaluru**.

This project demonstrates real-world implementation of:

- ✅ Django MVT Architecture  
- ✅ CRUD Operations  
- ✅ Django Forms & ModelForms  
- ✅ ForeignKey Relationships  
- ✅ Authentication System  
- ✅ Admin Panel  
- ✅ Role-Based Dashboards  
- ✅ Clean Routing (No manual URL typing)  
- ✅ Responsive & Colorful UI  

---

## 🚀 Project Overview

ClinicCare is a simple appointment booking system where:

- Patients can register and book appointments  
- Doctors can view their appointments  
- Admin can manage doctors, patients, and appointments  
- CRUD operations are demonstrated practically  

This project was built as a **hands-on learning session** where students coded along and learned debugging in real time.

---

## 🏗 Tech Stack

- Python 3.10+
- Django 5.x
- SQLite (default Django DB)
- HTML5
- CSS3
- Bootstrap (for responsive UI)

---

## 📂 Project Structure


Day_2_workshop/
│
├── config/ # Project settings
├── clinic/ # Main application
│ ├── models.py # Database models
│ ├── views.py # Business logic
│ ├── forms.py # Django forms
│ ├── urls.py # App routes
│ ├── templates/ # HTML templates
│
├── db.sqlite3 # Database file
├── manage.py # Django control file
└── README.md


---

## 🧠 Features Implemented

### 👤 Patient
- Register Patient
- View Patients List
- Edit Patient
- Delete Patient

### 🩺 Doctor
- Add Doctor (via Admin)
- View Doctor Dashboard
- See Assigned Appointments

### 📅 Appointment
- Book Appointment
- View All Appointments
- Update Appointment
- Cancel Appointment

---

## 🔐 Authentication & Roles

- User Registration
- Login / Logout
- Role-based redirection
- Separate dashboards for:
  - Patient
  - Doctor
  - Admin (default Django admin)

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Yallappagouda/Day_2_workshop.git
cd Day_2_workshop
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install django
4️⃣ Run Migrations
python manage.py makemigrations
python manage.py migrate
5️⃣ Create Superuser
python manage.py createsuperuser
6️⃣ Run Server
python manage.py runserver

Visit:

http://127.0.0.1:8000/

Admin Panel:

http://127.0.0.1:8000/admin/
📊 Database Tables Created

auth_user

clinic_patient

clinic_doctor

clinic_appointment

django_admin_log

django_session

🎓 Learning Outcomes

Students understood:

How MVT works internally

How models convert into database tables

How ForeignKey builds relationships

How CRUD works in real projects

How to debug template & routing errors

How to connect backend with frontend

💡 Workshop Context

📍 AIT College, Chikkamagaluru
🎯 4th Semester Computer Science Students
🧑‍🏫 Mentored as part of internship

Day 2 focused on building a complete production-style Django application with practical explanation.

📌 Author

Yallappagouda Patil
Django Mentor | Full Stack Developer | AI Enthusiast

GitHub: https://github.com/Yallappagouda

LinkedIn: (Add your LinkedIn URL)

⭐ If you found this helpful

Give this repository a ⭐ and share with fellow learners!


---

# 🚀 How to Add This to GitHub

Inside your project folder:

```bash
notepad README.md

Paste the content.

Then:

git add README.md
git commit -m "Added professional README for Day 2 Workshop"
git push origin main
