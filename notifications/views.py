from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Notification
from passes.models import PassRequest
from django.utils import timezone

@login_required
def notifications_list(request):
    notifications = Notification.objects.filter(
        student__roll_number=request.user.username
    ).order_by('-sent_at')
    return render(request, 'notifications/notifications_list.html',
                  {'notifications': notifications})

def create_notification(student, message):
    Notification.objects.create(
        student=student,
        message=message,
        sent_to=student.parent_phone,
        status='sent'
    )