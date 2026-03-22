from django.db import models
from students.models import Student

class Notification(models.Model):
    student    = models.ForeignKey(Student, on_delete=models.CASCADE)
    message    = models.TextField()
    sent_to    = models.CharField(max_length=15)
    sent_at    = models.DateTimeField(auto_now_add=True)
    status     = models.CharField(max_length=10, default='sent')

    def __str__(self):
        return f'SMS to {self.sent_to} at {self.sent_at}'