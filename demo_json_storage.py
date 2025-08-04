#!/usr/bin/env python3
"""
Demonstration script showing JSON storage in action
"""
import os
import sys
import django
import time
import json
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
from school.tasks import send_student_notification

def show_json_files():
    """Show the current state of JSON files"""
    print("📁 Current JSON files:")
    
    for filename in ['task_queue.json', 'task_running.json']:
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                content = json.load(f)
                print(f"  {filename}: {len(content)} tasks")
                if content:
                    print(f"    Content: {json.dumps(content, indent=2)}")
        else:
            print(f"  {filename}: File not found")
    print()

def demo_task_queuing():
    """Demonstrate task queuing"""
    print("📤 Queuing tasks...")
    
    # Queue some tasks
    send_notification.delay(user_id=1, msg="First message")
    send_notification.delay(user_id=2, msg="Second message")
    fetch_movie_data.delay(movie_id=100)
    send_student_notification.delay(student_id=50, message="Welcome!")
    
    print("✅ Tasks queued!")
    show_json_files()

def demo_task_processing():
    """Demonstrate task processing"""
    print("🔧 Starting task processor...")
    
    # Start task runner in background
    runner_thread = threading.Thread(target=task_runner, daemon=True)
    runner_thread.start()
    
    # Give it time to process all tasks
    print("⏳ Processing tasks...")
    time.sleep(8)
    
    print("✅ Processing complete!")
    show_json_files()

if __name__ == "__main__":
    print("🎬 JSON Storage Demonstration")
    print("=" * 40)
    
    # Step 1: Show initial state
    print("1️⃣ Initial state:")
    show_json_files()
    
    # Step 2: Queue tasks
    print("2️⃣ Queuing tasks:")
    demo_task_queuing()
    
    # Step 3: Process tasks
    print("3️⃣ Processing tasks:")
    demo_task_processing()
    
    print("🎉 Demonstration complete!")
    print("\n💡 Key Points:")
    print("  • Tasks are stored in task_queue.json")
    print("  • Background worker reads and processes tasks")
    print("  • Completed tasks are removed from the queue")
    print("  • JSON files persist across server restarts") 