from django.shortcuts import render
from django.http import HttpResponse
from .tasks import send_student_notification, process_grade_report, backup_student_data

# Create your views here.

def test_school_tasks(request):
    """Test view for school app background tasks"""
    send_student_notification.delay(student_id=101, message="Welcome to the new semester!")
    process_grade_report.delay(class_id=10)
    backup_student_data.delay()
    return HttpResponse("School tasks queued successfully!")
