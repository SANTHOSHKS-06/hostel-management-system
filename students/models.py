from django.db import models
import uuid, qrcode
from io import BytesIO
from django.core.files.base import ContentFile

class Student(models.Model):
    student_uid  = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    name         = models.CharField(max_length=100)
    roll_number  = models.CharField(max_length=20, unique=True)
    department   = models.CharField(max_length=100)
    room_number  = models.CharField(max_length=10)
    phone        = models.CharField(max_length=15)
    parent_phone = models.CharField(max_length=15)
    email        = models.EmailField()
    qr_code      = models.ImageField(upload_to='qr_codes/', blank=True)
    created_at   = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.qr_code:
            qr = qrcode.make(str(self.student_uid))
            buf = BytesIO()
            qr.save(buf, format='PNG')
            self.qr_code.save(
                f'qr_{self.student_uid}.png',
                ContentFile(buf.getvalue()),
                save=False
            )
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.name} ({self.roll_number})'