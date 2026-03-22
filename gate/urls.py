from django.urls import path
from . import views

urlpatterns = [
    path('hostel/', views.hostel_gate_scan,  name='hostel_gate'),
    path('college/', views.college_gate_scan, name='college_gate'),
]