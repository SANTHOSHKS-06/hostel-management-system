from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from students.models import Student
from passes.models import PassRequest
from django.utils import timezone

# OpenCV is optional — used only for server-side image QR decoding.
# The live camera QR scanner (jsQR) works without it.
try:
    import cv2
    import numpy as np
    OPENCV_AVAILABLE = True
except ImportError:
    OPENCV_AVAILABLE = False

try:
    from .ocr_utils import extract_roll_number
    OCR_AVAILABLE = True
except (ImportError, Exception):
    OCR_AVAILABLE = False

def decode_qr(image_file):
    """Server-side QR decode from uploaded image. Requires OpenCV."""
    if not OPENCV_AVAILABLE:
        return None  # Gracefully skip — client-side jsQR handles this
    img_array = np.frombuffer(image_file.read(), np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    detector = cv2.QRCodeDetector()
    data, _, _ = detector.detectAndDecode(img)
    return data

@login_required
def hostel_gate_scan(request):
    result = None
    if request.method == 'POST':
        try:
            uid = request.POST.get('qr_data')
            if not uid and request.FILES.get('qr_image'):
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
    if request.method == 'POST':
        try:
            uid = request.POST.get('qr_data')
            if not uid and request.FILES.get('qr_image'):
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

@login_required
def id_card_scan(request):
    result = None
    if request.method == 'POST' and request.FILES.get('id_image'):
        if not OCR_AVAILABLE:
            result = {'status': 'error', 'message': 'ID card scanning is not available on this server. Please use the QR code scanner instead.'}
        else:
            try:
                image_file = request.FILES['id_image']
                roll_number = extract_roll_number(image_file)

                if roll_number:
                    try:
                        student = Student.objects.get(roll_number=roll_number)
                        active_pass = PassRequest.objects.filter(
                            student=student,
                            status='approved',
                            return_deadline__gte=timezone.now()
                        ).first()

                        if active_pass:
                            result = {
                                'status': 'allowed',
                                'student': student,
                                'pass': active_pass,
                                'roll_number': roll_number,
                            }
                        else:
                            result = {
                                'status': 'denied',
                                'student': student,
                                'roll_number': roll_number,
                            }
                    except Student.DoesNotExist:
                        result = {
                            'status': 'not_found',
                            'roll_number': roll_number,
                        }
                else:
                    result = {'status': 'unreadable'}

            except Exception as e:
                result = {'status': 'error', 'message': str(e)}

    return render(request, 'gate/id_card_scan.html', {'result': result})
