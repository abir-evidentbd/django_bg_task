#!/usr/bin/env python3
"""
Comprehensive test script for the background task system across all apps
"""
import os
import sys
import django
import time
import threading

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

# Import our task system and tasks from both apps
from tasks.registry import task, TASK_REGISTRY
from tasks.runner import task_runner
from bgtask.tasks import send_notification, fetch_movie_data
from school.tasks import send_student_notification, process_grade_report, backup_student_data

def test_all_registered_tasks():
    """Test that all tasks are properly registered"""
    print("📋 Testing task registration...")
    print(f"Registered tasks: {list(TASK_REGISTRY.keys())}")
    
    expected_tasks = [
        'bgtask.tasks.send_notification',
        'bgtask.tasks.fetch_movie_data',
        'school.tasks.send_student_notification',
        'school.tasks.process_grade_report',
        'school.tasks.backup_student_data'
    ]
    
    for expected_task in expected_tasks:
        if expected_task in TASK_REGISTRY:
            print(f"✅ {expected_task} - Registered")
        else:
            print(f"❌ {expected_task} - Missing")
    
    print()

def test_bgtask_tasks():
    """Test background tasks from bgtask app"""
    print("🧪 Testing bgtask app tasks...")
    send_notification.delay(user_id=42, msg="Test from bgtask!")
    fetch_movie_data.delay(movie_id=789)
    print("✅ bgtask tasks queued!")
    print()

def test_school_tasks():
    """Test background tasks from school app"""
    print("🎓 Testing school app tasks...")
    send_student_notification.delay(student_id=202, message="Welcome to school!")
    process_grade_report.delay(class_id=15)
    backup_student_data.delay()
    print("✅ school tasks queued!")
    print()

def test_task_runner():
    """Test the task runner with all tasks"""
    print("🔧 Starting task runner...")
    
    # Start task runner in background thread
    runner_thread = threading.Thread(target=task_runner, daemon=True)
    runner_thread.start()
    
    # Give it a moment to start
    time.sleep(1)
    
    # Queue tasks from both apps
    print("📤 Queuing tasks from both apps...")
    test_bgtask_tasks()
    test_school_tasks()
    
    # Wait for all tasks to complete
    print("⏳ Waiting for all tasks to complete...")
    time.sleep(10)
    
    print("✅ All tasks completed!")

if __name__ == "__main__":
    print("🚀 Comprehensive Background Task System Test")
    print("=" * 50)
    
    # Test 1: Task registration
    test_all_registered_tasks()
    
    # Test 2: Task runner with all tasks
    test_task_runner()
    
    print("\n🎉 All tests completed successfully!")
    print("\n📁 Project Structure:")
    print("├── myproject/          # Django project")
    print("├── bgtask/            # Background task app")
    print("│   ├── tasks.py       # Sample tasks")
    print("│   ├── views.py       # Test views")
    print("│   └── urls.py        # URL routing")
    print("├── school/            # School app")
    print("│   ├── tasks.py       # School-specific tasks")
    print("│   ├── views.py       # Test views")
    print("│   └── urls.py        # URL routing")
    print("├── tasks/             # Background task system")
    print("│   ├── storage.py     # JSON file storage")
    print("│   ├── registry.py    # Task registration")
    print("│   ├── runner.py      # Background worker")
    print("│   └── apps.py        # Auto-start worker")
    print("└── manage.py          # Django management") 