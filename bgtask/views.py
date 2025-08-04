from django.shortcuts import render
from django.http import HttpResponse
from .tasks import send_notification, fetch_movie_data

# Create your views here.

def test_task(request):
    send_notification.delay(user_id=42, msg="Welcome back!")
    fetch_movie_data.delay(movie_id=123)
    return HttpResponse("Task queued!")
