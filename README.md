# Hostel Management System

A web-based hostel student exit and pass management system built with Django and MySQL.

## Features
- QR code based student identification
- Two-checkpoint gate verification (Hostel gate + College gate)
- Pass request and approval workflow
- Role-based dashboards (Student, Warden, Security, Faculty)
- Live student tracking and overdue alerts
- In-app notification system

## Tech Stack
- Backend: Django 6.0 (Python)
- Database: MySQL 8.0
- QR Scanning: OpenCV
- Frontend: HTML, CSS (Dark theme)

## Setup Instructions

### 1. Clone the repository
git clone https://github.com/SANTHOSHKS-06/hostel-management-system.git
cd hostel-management-system

### 2. Create virtual environment
python -m venv venv
venv\Scripts\activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Configure database
Create a MySQL database called hostel_db and update DATABASES in settings.py

### 5. Run migrations
python manage.py migrate

### 6. Run server
python manage.py runserver

## Demo Credentials
- Student: student1 / test1234
- Warden: warden1 / test1234
- Security: security1 / test1234
- Faculty: faculty1 / test1234