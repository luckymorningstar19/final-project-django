from django.shortcuts import get_object_or_404, render

from .models import Category, Course, Instructor


def course_list(request):
    """Lists all courses. Supports search by title and filter by instructor/category."""
    courses = Course.objects.select_related('instructor', 'category').all()

    query = request.GET.get('q', '').strip()
    instructor_id = request.GET.get('instructor', '').strip()
    category_id = request.GET.get('category', '').strip()

    if query:
        courses = courses.filter(title__icontains=query)
    if instructor_id:
        courses = courses.filter(instructor_id=instructor_id)
    if category_id:
        courses = courses.filter(category_id=category_id)

    context = {
        'courses': courses,
        'instructors': Instructor.objects.all(),
        'categories': Category.objects.all(),
        'query': query,
        'selected_instructor': instructor_id,
        'selected_category': category_id,
    }
    return render(request, 'courses/course_list.html', context)


def course_detail(request, pk):
    """Shows a single course, its instructor, and its enrolled students."""
    course = get_object_or_404(
        Course.objects.select_related('instructor', 'category'), pk=pk
    )
    enrollments = course.enrollments.select_related('student__user')
    return render(request, 'courses/course_detail.html', {
        'course': course,
        'enrollments': enrollments,
    })


def instructor_detail(request, pk):
    """Bonus: instructor page listing every course they teach."""
    instructor = get_object_or_404(Instructor, pk=pk)
    return render(request, 'courses/instructor_detail.html', {
        'instructor': instructor,
        'courses': instructor.courses.all(),
    })
