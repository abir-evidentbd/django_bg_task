# Django Background Task System - Complete Manual

## 📖 Table of Contents
1. [Quick Start Guide](#quick-start-guide)
2. [How to Use .delay() Method](#how-to-use-delay-method)
3. [Creating Background Tasks](#creating-background-tasks)
4. [Using Tasks in Different Contexts](#using-tasks-in-different-contexts)
5. [Running the Project](#running-the-project)
6. [Limitations and Considerations](#limitations-and-considerations)
7. [Troubleshooting](#troubleshooting)
8. [Advanced Usage](#advanced-usage)

---

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.x
- Django (installed via `sudo apt install python3-django`)

### Project Setup
```bash
# Navigate to project directory
cd "/home/evidentbd/Desktop/app testing"

# Run migrations
python3 manage.py migrate

# Test the system
python3 test_all_tasks.py
```

---

## 🎯 How to Use .delay() Method

### Basic Syntax
```python
# Define a task
@task
def my_function(param1, param2, keyword_param="default"):
    # Your background work here
    pass

# Use .delay() to queue the task
my_function.delay(param1, param2, keyword_param="value")
```

### Real Examples

#### 1. Simple Task
```python
from tasks.registry import task

@task
def send_email(to_email, subject, message):
    print(f"📧 Sending email to {to_email}: {subject}")
    # Your email sending logic here
    time.sleep(1)  # Simulate work

# Usage
send_email.delay("user@example.com", "Welcome", "Hello!")
```

#### 2. Task with Multiple Parameters
```python
@task
def process_user_data(user_id, data_type, priority="normal"):
    print(f"🔄 Processing {data_type} for user {user_id} (priority: {priority})")
    # Your processing logic here

# Usage
process_user_data.delay(123, "profile", priority="high")
```

#### 3. Task with No Parameters
```python
@task
def daily_cleanup():
    print("🧹 Running daily cleanup...")
    # Your cleanup logic here

# Usage
daily_cleanup.delay()
```

---

## 📝 Creating Background Tasks

### Step 1: Create tasks.py in Your App
```bash
# In your Django app directory
touch myapp/tasks.py
```

### Step 2: Define Your Tasks
```python
# myapp/tasks.py
from tasks.registry import task
import time

@task
def send_notification(user_id, message):
    print(f"📨 Sending notification to user {user_id}: {message}")
    # Your notification logic here
    time.sleep(1)

@task
def generate_report(report_type, date_range):
    print(f"📊 Generating {report_type} report for {date_range}")
    # Your report generation logic here
    time.sleep(3)

@task
def backup_database():
    print("💾 Starting database backup...")
    # Your backup logic here
    time.sleep(5)
    print("✅ Backup completed!")
```

### Step 3: Import and Use in Views
```python
# myapp/views.py
from django.http import HttpResponse
from .tasks import send_notification, generate_report, backup_database

def dashboard_view(request):
    # Queue background tasks
    send_notification.delay(user_id=request.user.id, message="Dashboard accessed")
    return HttpResponse("Dashboard loaded!")

def admin_view(request):
    # Queue multiple tasks
    generate_report.delay("monthly", "2024-01")
    backup_database.delay()
    return HttpResponse("Admin tasks queued!")
```

---

## 🔧 Using Tasks in Different Contexts

### 1. In Django Views
```python
from django.http import HttpResponse
from .tasks import my_task

def my_view(request):
    # Queue task when view is called
    my_task.delay(param1="value1", param2="value2")
    return HttpResponse("Task queued!")
```

### 2. In Django Models
```python
from django.db import models
from .tasks import send_welcome_email

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    
    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        
        if is_new:
            # Queue welcome email for new users
            send_welcome_email.delay(self.email, self.name)
```

### 3. In Django Signals
```python
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order
from .tasks import process_order

@receiver(post_save, sender=Order)
def order_created(sender, instance, created, **kwargs):
    if created:
        # Queue order processing
        process_order.delay(instance.id)
```

### 4. In Django Management Commands
```python
# management/commands/process_data.py
from django.core.management.base import BaseCommand
from myapp.tasks import process_large_dataset

class Command(BaseCommand):
    help = 'Process large dataset in background'
    
    def handle(self, *args, **options):
        # Queue background processing
        process_large_dataset.delay()
        self.stdout.write("Dataset processing queued!")
```

### 5. In Django Templates (via Custom Template Tags)
```python
# templatetags/task_tags.py
from django import template
from myapp.tasks import log_page_view

register = template.Library()

@register.simple_tag
def queue_page_log(page_name):
    log_page_view.delay(page_name)
    return ""
```

```html
<!-- In template -->
{% load task_tags %}
{% queue_page_log "homepage" %}
```

---

## 🏃 Running the Project

### Method 1: Test Scripts (Recommended)
```bash
# Basic test
python3 test_bgtask.py

# Comprehensive test
python3 test_all_tasks.py

# JSON storage demonstration
python3 demo_json_storage.py
```

### Method 2: Django Server (If Directory Issues Resolved)
```bash
# Start Django server
python3 manage.py runserver

# In another terminal, test via curl
curl http://localhost:8000/bgtask/test-task/
curl http://localhost:8000/school/test-tasks/
```

### Method 3: Custom Test Script
```python
# Create your own test script
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

# Import and test your tasks
from myapp.tasks import my_task
my_task.delay(param1="test")
```

---

## ⚠️ Limitations and Considerations

### 🚫 What .delay() Cannot Do

#### 1. No Return Values
```python
@task
def calculate_sum(a, b):
    return a + b

# ❌ This won't work - no return value
result = calculate_sum.delay(5, 3)  # Returns None, not 8
```

#### 2. No Real-time Status
```python
# ❌ No way to check if task is running/completed
task = my_task.delay()
# task.status  # AttributeError - no status tracking
```

#### 3. No Task Chaining
```python
# ❌ Cannot chain tasks like Celery
task1 = task_a.delay()
task2 = task_b.delay()  # Cannot depend on task1
```

#### 4. No Retry Mechanism
```python
# ❌ Failed tasks are lost forever
@task
def risky_task():
    if random.random() < 0.5:
        raise Exception("Random failure")
    # No automatic retry
```

### 🔄 Workarounds for Limitations

#### 1. Store Results in Database
```python
from django.db import models

class TaskResult(models.Model):
    task_name = models.CharField(max_length=100)
    result = models.TextField()
    completed = models.BooleanField(default=False)

@task
def calculate_with_storage(a, b):
    result = a + b
    TaskResult.objects.create(
        task_name="calculate_sum",
        result=str(result),
        completed=True
    )

# Usage
calculate_with_storage.delay(5, 3)
# Later check: TaskResult.objects.filter(task_name="calculate_sum").first()
```

#### 2. Use Django Signals for Status
```python
from django.db.models.signals import post_save
from django.dispatch import receiver

class TaskLog(models.Model):
    task_name = models.CharField(max_length=100)
    status = models.CharField(max_length=20)  # pending, running, completed, failed
    created_at = models.DateTimeField(auto_now_add=True)

@task
def tracked_task():
    # Log start
    TaskLog.objects.create(task_name="tracked_task", status="running")
    
    try:
        # Your work here
        time.sleep(2)
        
        # Log success
        TaskLog.objects.filter(task_name="tracked_task").update(status="completed")
    except Exception as e:
        # Log failure
        TaskLog.objects.filter(task_name="tracked_task").update(status="failed")
        raise
```

#### 3. Manual Retry Logic
```python
@task
def retryable_task(max_retries=3):
    for attempt in range(max_retries):
        try:
            # Your work here
            return  # Success
        except Exception as e:
            if attempt == max_retries - 1:
                raise  # Final failure
            time.sleep(2 ** attempt)  # Exponential backoff
```

---

## 🔍 Troubleshooting

### Common Issues

#### 1. Task Not Running
```bash
# Check if background worker started
python3 test_bgtask.py

# Check JSON files
cat task_queue.json
cat task_running.json
```

#### 2. Import Errors
```python
# Make sure tasks are imported
from tasks.registry import task

# Check app is in INSTALLED_APPS
# myproject/settings.py
INSTALLED_APPS = [
    # ...
    'myapp',
    'tasks',
]
```

#### 3. Directory Issues
```bash
# If you get path errors, rename directory
mv "app testing" app_testing
cd app_testing
```

#### 4. Task Registration Issues
```python
# Check if task is registered
from tasks.registry import TASK_REGISTRY
print(TASK_REGISTRY.keys())
```

### Debug Mode
```python
# Add debug prints to your tasks
@task
def debug_task(param):
    print(f"🔍 Debug: Starting task with param={param}")
    try:
        # Your work here
        print(f"🔍 Debug: Task completed successfully")
    except Exception as e:
        print(f"🔍 Debug: Task failed with error: {e}")
        raise
```

---

## 🚀 Advanced Usage

### 1. Task with Database Operations
```python
from django.contrib.auth.models import User
from tasks.registry import task

@task
def create_user_report(user_id):
    user = User.objects.get(id=user_id)
    
    # Generate report
    report_data = {
        'username': user.username,
        'email': user.email,
        'date_joined': user.date_joined.isoformat(),
    }
    
    # Save to database
    UserReport.objects.create(
        user=user,
        data=report_data,
        generated_at=timezone.now()
    )
```

### 2. Task with External API Calls
```python
import requests
from tasks.registry import task

@task
def fetch_weather_data(city):
    try:
        response = requests.get(f"https://api.weatherapi.com/v1/current.json?key=YOUR_KEY&q={city}")
        data = response.json()
        
        # Save to database
        WeatherData.objects.create(
            city=city,
            temperature=data['current']['temp_c'],
            condition=data['current']['condition']['text']
        )
    except Exception as e:
        print(f"Failed to fetch weather for {city}: {e}")
```

### 3. Task with File Operations
```python
import os
from tasks.registry import task

@task
def process_uploaded_file(file_path):
    if os.path.exists(file_path):
        # Process the file
        with open(file_path, 'r') as f:
            content = f.read()
        
        # Do something with content
        processed_content = content.upper()
        
        # Save processed file
        output_path = file_path.replace('.txt', '_processed.txt')
        with open(output_path, 'w') as f:
            f.write(processed_content)
```

### 4. Periodic Tasks (Manual Implementation)
```python
from django.utils import timezone
from datetime import timedelta
from tasks.registry import task

@task
def check_for_periodic_tasks():
    """Check if periodic tasks need to be run"""
    now = timezone.now()
    
    # Check daily tasks
    last_daily = TaskLog.objects.filter(
        task_name="daily_cleanup",
        status="completed"
    ).order_by('-created_at').first()
    
    if not last_daily or (now - last_daily.created_at) > timedelta(days=1):
        daily_cleanup.delay()
```

---

## 📋 Best Practices

### 1. Task Design
- Keep tasks focused and single-purpose
- Handle exceptions gracefully
- Use meaningful task names
- Add logging for debugging

### 2. Performance
- Don't queue too many tasks at once
- Use appropriate sleep times in tasks
- Monitor JSON file sizes

### 3. Error Handling
- Always wrap task logic in try-catch
- Log errors for debugging
- Consider implementing retry logic

### 4. Testing
- Test tasks individually
- Use the provided test scripts
- Monitor JSON files during development

---

## 🎯 Summary

The `.delay()` method provides a simple way to run background tasks in Django without external dependencies. While it has limitations compared to Celery, it's perfect for:

- ✅ Learning and prototyping
- ✅ Small to medium projects
- ✅ When you can't use Redis
- ✅ Educational purposes

Remember: This system is designed for simplicity and learning. For production applications with high requirements, consider migrating to Celery, django-q, or huey. 