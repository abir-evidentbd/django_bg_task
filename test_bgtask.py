#!/usr/bin/env python3
"""
Test script for the background task system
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

# Import our task system
from tasks.registry import task
from tasks.runner import task_runner
from bgtask.tasks import send_notification, fetch_movie_data

def test_basic_task():
    """Test basic task functionality"""
    print("🧪 Testing basic task functionality...")
    
    # Test task registration
    print(f"📋 Registered tasks: {list(task.__globals__.get('TASK_REGISTRY', {}).keys())}")
    
    # Test task queuing
    print("📤 Queuing tasks...")
    send_notification.delay(user_id=42, msg="Test message!")
    fetch_movie_data.delay(movie_id=123)
    
    print("✅ Tasks queued successfully!")

def test_task_runner():
    """Test the task runner in a separate thread"""
    print("🔧 Starting task runner in background...")
    
    # Start task runner in background thread
    runner_thread = threading.Thread(target=task_runner, daemon=True)
    runner_thread.start()
    
    # Give it a moment to start
    time.sleep(1)
    
    # Queue some tasks
    print("📤 Queuing test tasks...")
    send_notification.delay(user_id=100, msg="Hello from test!")
    fetch_movie_data.delay(movie_id=456)
    
    # Wait for tasks to complete
    print("⏳ Waiting for tasks to complete...")
    time.sleep(5)
    
    print("✅ Test completed!")

if __name__ == "__main__":
    print("🚀 Testing Background Task System")
    print("=" * 40)
    
    # Test 1: Basic functionality
    test_basic_task()
    print()
    
    # Test 2: Task runner
    test_task_runner()
    print()
    
    print("🎉 All tests completed!") 