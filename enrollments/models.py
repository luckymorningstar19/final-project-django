from django.db import models

from accounts.models import Student
from courses.models import Course


class Enrollment(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='enrollments',
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments',
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-enrolled_at']
        # Bonus: a student can't enroll in the same course twice.
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'course'], name='unique_student_course'
            )
        ]

    def __str__(self):
        return f'{self.student} -> {self.course}'
