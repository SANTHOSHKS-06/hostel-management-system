from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import PassRequestForm
from .models import PassRequest
from students.models import Student
from django.utils import timezone
from notifications.views import create_notification
@login_required
def apply_pass(request, pass_type='outpass'):
    try:
        student = Student.objects.get(roll_number=request.user.username)
    except Student.DoesNotExist:
        return render(request, 'passes/apply_pass.html', {
            'error': 'Your student profile is not set up yet. Please contact the warden.',
            'form': PassRequestForm(),
            'pass_type': pass_type
        })
    if request.method == 'POST':
        form = PassRequestForm(request.POST)
        if form.is_valid():
            pass_req = form.save(commit=False)
            pass_req.student = student
            pass_req.pass_type = pass_type
            pass_req.status = 'pending'
            pass_req.save()
            return redirect('pass_success')
    else:
        form = PassRequestForm(initial={'pass_type': pass_type})
    return render(request, 'passes/apply_pass.html', {
        'form': form,
        'student': student,
        'pass_type': pass_type
    })
@login_required
def pass_success(request):
    return render(request, 'passes/pass_success.html')

@login_required
def my_passes(request):
    try:
        student = Student.objects.get(roll_number=request.user.username)
        passes = PassRequest.objects.filter(student=student).order_by('-created_at')
    except Student.DoesNotExist:
        passes = []
    return render(request, 'passes/my_passes.html', {'passes': passes})

@login_required
def pending_requests(request):
    pending = PassRequest.objects.filter(status='pending').order_by('-created_at')
    return render(request, 'passes/pending_requests.html', {'pending': pending})

@login_required
def approve_pass(request, pass_id):
    pass_req = get_object_or_404(PassRequest, id=pass_id)
    pass_req.status = 'approved'
    pass_req.current_status = 'approved'
    pass_req.save()
    create_notification(
        pass_req.student,
        f'Your {pass_req.get_pass_type_display()} request to {pass_req.destination} has been APPROVED. Return by: {pass_req.return_deadline.strftime("%d %b %Y %I:%M %p")}'
    )
    return redirect('pending_requests')

@login_required
def reject_pass(request, pass_id):
    pass_req = get_object_or_404(PassRequest, id=pass_id)
    pass_req.status = 'rejected'
    pass_req.save()
    create_notification(
        pass_req.student,
        f'Your {pass_req.get_pass_type_display()} request to {pass_req.destination} has been REJECTED by the warden.'
    )
    return redirect('pending_requests')

@login_required
def warden_all_passes(request):
    all_passes = PassRequest.objects.all().order_by('-created_at')
    return render(request, 'passes/all_passes.html', {'all_passes': all_passes})

@login_required
def students_out(request):
    out = PassRequest.objects.filter(
        current_status__in=['hostel_exited', 'campus_exited']
    ).order_by('-hostel_exit_at')
    return render(request, 'passes/students_out.html', {'out': out})

@login_required
def overdue_students(request):
    overdue = PassRequest.objects.filter(
        status='approved',
        return_deadline__lt=timezone.now(),
        current_status__in=['hostel_exited', 'campus_exited']
    ).order_by('return_deadline')
    return render(request, 'passes/overdue_students.html', {'overdue': overdue})