from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from students.models import Student
from subjects.models import Subject
from enrollments.models import Enrollment
from forms import RegisterForm

@login_required
def dashboard(request):
    student_count = Student.objects.count()
    subject_count = Subject.objects.count()
    enrollment_count = Enrollment.objects.count()
    recent_enrollments = Enrollment.objects.select_related('student', 'subject').order_by('-date_enrolled')[:5]
    return render(request, 'dashboard.html', {
        'student_count': student_count,
        'subject_count': subject_count,
        'enrollment_count': enrollment_count,
        'recent_enrollments': recent_enrollments,
    })

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})