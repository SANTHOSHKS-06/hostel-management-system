from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import UserProfile

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            profile = UserProfile.objects.get(user=user)
            # send each role to their own dashboard
            if profile.role == 'student':
                return redirect('student_dashboard')
            elif profile.role == 'warden':
                return redirect('warden_dashboard')
            elif profile.role == 'security':
                return redirect('security_dashboard')
            elif profile.role == 'faculty':
                return redirect('faculty_dashboard')
        else:
            return render(request, 'accounts/login.html', {'error': 'Invalid username or password'})
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def student_dashboard(request):
    return render(request, 'accounts/student_dashboard.html')

@login_required
def warden_dashboard(request):
    return render(request, 'accounts/warden_dashboard.html')

@login_required
def security_dashboard(request):
    return render(request, 'accounts/security_dashboard.html')

@login_required
def faculty_dashboard(request):
    return render(request, 'accounts/faculty_dashboard.html')