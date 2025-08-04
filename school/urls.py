from django.urls import path
from .views import test_school_tasks

urlpatterns = [
    path('test-tasks/', test_school_tasks, name='test_school_tasks'),
] 