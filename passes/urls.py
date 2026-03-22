from django.urls import path
from . import views

urlpatterns = [
    path('apply/',                views.apply_pass,        name='apply_pass'),
    path('success/',              views.pass_success,      name='pass_success'),
    path('my/',                   views.my_passes,         name='my_passes'),
    path('pending/',              views.pending_requests,  name='pending_requests'),
    path('approve/<int:pass_id>/', views.approve_pass,     name='approve_pass'),
    path('reject/<int:pass_id>/',  views.reject_pass,      name='reject_pass'),
    path('all/',                  views.warden_all_passes, name='all_passes'),
    path('out/',                  views.students_out,      name='students_out'),
    path('overdue/',              views.overdue_students,  name='overdue_students'),
]