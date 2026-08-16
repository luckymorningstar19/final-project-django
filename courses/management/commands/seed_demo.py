from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from accounts.models import Student
from courses.models import Category, Course, Instructor
from enrollments.models import Enrollment


class Command(BaseCommand):
    help = 'Populates the database with a small set of demo instructors, courses, and one student.'

    def handle(self, *args, **options):
        if Instructor.objects.exists():
            self.stdout.write(self.style.WARNING('Demo data already present -- skipping.'))
            return

        elena = Instructor.objects.create(
            name='Dr. Elena Vasquez',
            email='elena@example.com',
            bio='PhD in Computer Science, 10 years teaching web development.',
        )
        marcus = Instructor.objects.create(
            name='Marcus Chen',
            email='marcus@example.com',
            bio='Data scientist and long-time Python instructor.',
        )

        programming = Category.objects.create(name='Programming')
        data_science = Category.objects.create(name='Data Science')

        c1 = Course.objects.create(
            title='Introduction to Django',
            description='Learn to build web apps with Django from the ground up.',
            instructor=elena,
            category=programming,
        )
        Course.objects.create(
            title='Advanced Python',
            description='Deep dive into Python internals, decorators, and async.',
            instructor=elena,
            category=programming,
        )
        Course.objects.create(
            title='Data Analysis with Pandas',
            description='Wrangle and visualize real-world datasets.',
            instructor=marcus,
            category=data_science,
        )

        if not User.objects.filter(username='jane').exists():
            user = User.objects.create_user('jane', 'jane@example.com', 'password123')
            student = Student.objects.create(user=user)
            Enrollment.objects.create(student=student, course=c1)

        self.stdout.write(self.style.SUCCESS(
            'Demo data created. Log in as username "jane" / password "password123" to see a sample enrollment.'
        ))
