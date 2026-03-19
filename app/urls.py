from django.urls import path
from .views import home, GetAllStudents, GetStudent

urlpatterns = [
    path('', home, name='home'),
    path('students/', GetAllStudents.as_view(), name='get_all_students'),
    path('students/<int:pk>/', GetStudent.as_view(), name='get_student')
]