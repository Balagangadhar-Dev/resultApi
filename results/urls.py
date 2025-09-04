from django.urls import path
from .views import StudentDetailView

urlpatterns = [
    # The only URL pattern we need is the one to get a specific student's details.
    path('students/<str:roll_number>/', StudentDetailView.as_view(), name='student-detail'),
]
