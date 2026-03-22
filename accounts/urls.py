from django.urls import path
from . import views

urlpatterns = [
    path('',         views.login_view,        name='login'),
    path('logout/',  views.logout_view,        name='logout'),
    path('student/', views.student_dashboard,  name='student_dashboard'),
    path('warden/',  views.warden_dashboard,   name='warden_dashboard'),
    path('security/',views.security_dashboard, name='security_dashboard'),
    path('faculty/', views.faculty_dashboard,  name='faculty_dashboard'),
]