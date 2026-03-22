from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from students.models import Student
from passes.models import PassRequest
from django.utils import timezone
import cv2
import numpy as np

def decode_qr(image_file):
    img_array = np.frombuffer(image_file.read(), np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    detector = cv2.QRCodeDetector()
    data, _, _ = detector.detectAndDecode(img)
    return data

@login_required
def hostel_gate_scan(request):
    result = None
    if request.method == 'POST' and request.FILES.get('qr_image'):
        try:
            uid = decode_qr(request.FILES['qr_image'])
            if uid:
                student = Student.objects.get(student_uid=uid)
                active_pass = PassRequest.objects.filter(
                    student=student,
                    status='approved',
                    return_deadline__gte=timezone.now()
                ).first()
                if active_pass:
                    if not active_pass.hostel_exit_at:
                        active_pass.hostel_exit_at = timezone.now()
                        active_pass.current_status = 'hostel_exited'
                        active_pass.save()
                        action = 'exit'
                    else:
                        active_pass.hostel_entry_at = timezone.now()
                        active_pass.current_status = 'returned'
                        active_pass.status = 'returned'
                        active_pass.save()
                        action = 'entry'
                    result = {
                        'status': 'allowed',
                        'student': student,
                        'pass': active_pass,
                        'action': action,
                    }
                else:
                    result = {'status': 'denied', 'student': student}
            else:
                result = {'status': 'invalid'}
        except Student.DoesNotExist:
            result = {'status': 'invalid'}
        except Exception as e:
            result = {'status': 'error', 'message': str(e)}
    return render(request, 'gate/hostel_gate.html', {'result': result})

@login_required
def college_gate_scan(request):
    result = None
    if request.method == 'POST' and request.FILES.get('qr_image'):
        try:
            uid = decode_qr(request.FILES['qr_image'])
            if uid:
                student = Student.objects.get(student_uid=uid)
                active_pass = PassRequest.objects.filter(
                    student=student,
                    status='approved',
                    current_status='hostel_exited',
                    return_deadline__gte=timezone.now()
                ).first()
                if active_pass:
                    if not active_pass.college_exit_at:
                        active_pass.college_exit_at = timezone.now()
                        active_pass.current_status = 'campus_exited'
                        active_pass.save()
                        action = 'exit'
                    else:
                        active_pass.college_entry_at = timezone.now()
                        active_pass.current_status = 'campus_entered'
                        active_pass.save()
                        action = 'entry'
                    result = {
                        'status': 'allowed',
                        'student': student,
                        'pass': active_pass,
                        'action': action,
                    }
                else:
                    result = {'status': 'denied', 'student': student}
            else:
                result = {'status': 'invalid'}
        except Student.DoesNotExist:
            result = {'status': 'invalid'}
        except Exception as e:
            result = {'status': 'error', 'message': str(e)}
    return render(request, 'gate/college_gate.html', {'result': result})
