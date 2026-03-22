from django.urls import path
from . import views

urlpatterns = [
    path('register/',         views.register_student, name='register_student'),
    path('all/',              views.all_students,     name='all_students'),
    path('qr/<int:student_id>/', views.view_qr,      name='view_qr'),
    path('my-qr/',            views.my_qr,            name='my_qr'),
    path('profile/', views.my_profile, name='my_profile'),
]