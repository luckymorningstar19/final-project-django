from django.urls import path

from . import views

app_name = 'enrollments'

urlpatterns = [
    path('enroll/', views.enroll, name='enroll'),
    path('<int:pk>/edit/', views.enrollment_edit, name='enrollment_edit'),
    path('<int:pk>/cancel/', views.enrollment_cancel, name='enrollment_cancel'),
]
