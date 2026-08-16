from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import StudentRegisterForm
from .models import Student


def register(request):
    """Registering through this page always creates a Student."""
    if request.user.is_authenticated:
        return redirect('accounts:profile')

    if request.method == 'POST':
        form = StudentRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Student.objects.create(user=user)
            login(request, user)
            return redirect('accounts:profile')
    else:
        form = StudentRegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile(request):
    """Profile page for a logged-in student, showing their enrolled courses."""
    student, _ = Student.objects.get_or_create(user=request.user)
    enrollments = student.enrollments.select_related('course__instructor')
    return render(request, 'accounts/profile.html', {
        'student': student,
        'enrollments': enrollments,
    })
