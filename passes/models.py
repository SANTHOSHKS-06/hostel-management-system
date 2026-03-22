from django.db import models
from students.models import Student

class PassRequest(models.Model):

    PASS_TYPE = [
        ('outpass', 'Out Pass'),
        ('leave',   'Leave'),
    ]
    STATUS = [
        ('pending',         'Pending'),
        ('approved',        'Approved'),
        ('rejected',        'Rejected'),
    ]
    CURRENT_STATUS = [
        ('approved',        'Approved'),
        ('hostel_exited',   'Hostel Exited'),
        ('campus_exited',   'Campus Exited'),
        ('campus_entered',  'Campus Entered'),
        ('returned',        'Returned'),
    ]

    student          = models.ForeignKey(Student, on_delete=models.CASCADE)
    pass_type        = models.CharField(max_length=10, choices=PASS_TYPE)
    reason           = models.TextField()
    destination      = models.CharField(max_length=200)
    departure_date   = models.DateField()
    return_deadline  = models.DateTimeField()
    status           = models.CharField(max_length=10, choices=STATUS, default='pending')
    current_status   = models.CharField(max_length=20, choices=CURRENT_STATUS, blank=True)

    # gate timestamps
    hostel_exit_at   = models.DateTimeField(null=True, blank=True)
    college_exit_at  = models.DateTimeField(null=True, blank=True)
    college_entry_at = models.DateTimeField(null=True, blank=True)
    hostel_entry_at  = models.DateTimeField(null=True, blank=True)

    # exit token for college gate verification
    exit_token       = models.CharField(max_length=10, blank=True)
    exit_token_expiry= models.DateTimeField(null=True, blank=True)

    # overdue alert tracking
    alerted          = models.BooleanField(default=False)
    alert_sent_at    = models.DateTimeField(null=True, blank=True)

    created_at       = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.student.name} - {self.pass_type} - {self.status}'