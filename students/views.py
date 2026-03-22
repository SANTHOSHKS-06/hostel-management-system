from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from accounts.models import UserProfile
from .models import Student
import qrcode
from io import BytesIO
from django.core.files.base import ContentFile

@login_required
def register_student(request):
    if request.method == 'POST':
        # create login user
        username = request.POST['roll_number']
        password = request.POST['password']
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=request.POST['name']
        )
        UserProfile.objects.create(user=user, role='student',
                                   phone=request.POST['phone'])
        # create student profile + auto generate QR
        student = Student.objects.create(
            name=request.POST['name'],
            roll_number=username,
            department=request.POST['department'],
            room_number=request.POST['room_number'],
            phone=request.POST['phone'],
            parent_phone=request.POST['parent_phone'],
            email=request.POST['email'],
        )
        return redirect('all_students')
    return render(request, 'students/register_student.html')

@login_required
def all_students(request):
    students = Student.objects.all().order_by('name')
    return render(request, 'students/all_students.html', {'students': students})

@login_required
def view_qr(request, student_id):
    student = Student.objects.get(id=student_id)
    return render(request, 'students/view_qr.html', {'student': student})

@login_required
def my_qr(request):
    try:
        student = Student.objects.get(roll_number=request.user.username)
        return render(request, 'students/view_qr.html', {'student': student})
    except Student.DoesNotExist:
        return render(request, 'students/view_qr.html', {'error': 'Profile not found'})
@login_required
def my_profile(request):
    try:
        student = Student.objects.get(roll_number=request.user.username)
        return render(request, 'students/my_profile.html', {'student': student})
    except Student.DoesNotExist:
        return render(request, 'students/my_profile.html', {'error': 'Profile not found'})