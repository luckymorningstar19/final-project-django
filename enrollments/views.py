from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from accounts.models import Student

from .forms import EnrollmentForm
from .models import Enrollment


@login_required
def enroll(request):
    """Lets a logged-in student enroll in a course."""
    student, _ = Student.objects.get_or_create(user=request.user)

    initial = {}
    course_id = request.GET.get('course')
    if course_id:
        initial['course'] = course_id

    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            course = form.cleaned_data['course']
            # Bonus: prevent enrolling in the same course twice.
            if Enrollment.objects.filter(student=student, course=course).exists():
                form.add_error('course', 'You are already enrolled in this course.')
            else:
                enrollment = form.save(commit=False)
                enrollment.student = student
                enrollment.save()
                messages.success(request, f'You are now enrolled in "{course.title}".')
                return redirect('accounts:profile')
    else:
        form = EnrollmentForm(initial=initial)

    return render(request, 'enrollments/enrollment_form.html', {'form': form, 'mode': 'enroll'})


@login_required
def enrollment_edit(request, pk):
    """Lets a student change which course an existing enrollment points to."""
    enrollment = get_object_or_404(Enrollment, pk=pk, student__user=request.user)

    if request.method == 'POST':
        form = EnrollmentForm(request.POST, instance=enrollment)
        if form.is_valid():
            new_course = form.cleaned_data['course']
            duplicate = (
                Enrollment.objects.filter(student=enrollment.student, course=new_course)
                .exclude(pk=enrollment.pk)
                .exists()
            )
            if duplicate:
                form.add_error('course', 'You are already enrolled in this course.')
            else:
                form.save()
                messages.success(request, 'Your enrollment was updated.')
                return redirect('accounts:profile')
    else:
        form = EnrollmentForm(instance=enrollment)

    return render(request, 'enrollments/enrollment_form.html', {
        'form': form,
        'mode': 'edit',
        'enrollment': enrollment,
    })


@login_required
def enrollment_cancel(request, pk):
    """Lets a student cancel (delete) their own enrollment."""
    enrollment = get_object_or_404(Enrollment, pk=pk, student__user=request.user)

    if request.method == 'POST':
        course_title = enrollment.course.title
        enrollment.delete()
        messages.success(request, f'Your enrollment in "{course_title}" was cancelled.')
        return redirect('accounts:profile')

    return render(request, 'enrollments/enrollment_confirm_cancel.html', {'enrollment': enrollment})
