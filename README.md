# Django Background Task System

A lightweight, custom background task system for Django that works without Redis or external dependencies. Tasks are stored in JSON files and run automatically when you start `python manage.py runserver`.

## 🎯 Features

- ✅ **No external dependencies** - No Redis, RabbitMQ, or additional services required
- ✅ **Automatic startup** - Background worker starts with `python manage.py runserver`
- ✅ **Celery-like syntax** - Use `.delay()` method just like Celery
- ✅ **Thread-safe** - Uses file locks for safe concurrent access
- ✅ **Cross-app support** - Tasks can be defined in any Django app
- ✅ **Persistent queue** - Tasks survive server restarts (stored in JSON files)

## 📁 Project Structure

```
myproject/
├── myproject/          # Django project settings
├── bgtask/            # Background task app
│   ├── tasks.py       # Sample tasks
│   ├── views.py       # Test views
│   └── urls.py        # URL routing
├── school/            # School app
│   ├── tasks.py       # School-specific tasks
│   ├── views.py       # Test views
│   └── urls.py        # URL routing
├── tasks/             # Background task system
│   ├── storage.py     # JSON file storage
│   ├── registry.py    # Task registration
│   ├── runner.py      # Background worker
│   └── apps.py        # Auto-start worker
├── manage.py          # Django management
├── test_bgtask.py     # Basic test script
├── test_all_tasks.py  # Comprehensive test script
└── README.md          # This file
```

## 🚀 Quick Start

### 1. Define Background Tasks

Create a `tasks.py` file in any Django app:

```python
# myapp/tasks.py
from tasks.registry import task
import time

@task
def send_email(user_id, message):
    print(f"📧 Sending email to user {user_id}: {message}")
    time.sleep(1)  # Simulate email sending

@task
def process_data(data_id):
    print(f"🔄 Processing data {data_id}")
    time.sleep(2)  # Simulate processing
```

### 2. Use Tasks in Views

```python
# myapp/views.py
from django.http import HttpResponse
from .tasks import send_email, process_data

def trigger_tasks(request):
    # Queue background tasks
    send_email.delay(user_id=123, message="Welcome!")
    process_data.delay(data_id=456)
    
    return HttpResponse("Tasks queued!")
```

### 3. Run the Server

```bash
python manage.py runserver
```

You'll see:
```
🔧 Background task runner started...
🏃 Running task: myapp.tasks.send_email
📧 Sending email to user 123: Welcome!
✅ Completed: myapp.tasks.send_email
```

## 🧪 Testing

### Run Basic Test
```bash
python3 test_bgtask.py
```

### Run Comprehensive Test
```bash
python3 test_all_tasks.py
```

### Test via Web Interface
If the server runs successfully, you can test via:
- `http://localhost:8000/bgtask/test-task/` - Test bgtask app tasks
- `http://localhost:8000/school/test-tasks/` - Test school app tasks

## 📋 Available Tasks

### bgtask App
- `send_notification(user_id, msg)` - Send user notifications
- `fetch_movie_data(movie_id)` - Fetch movie metadata

### school App
- `send_student_notification(student_id, message)` - Send student notifications
- `process_grade_report(class_id)` - Generate grade reports
- `backup_student_data()` - Backup student data

## 🔧 How It Works

### 1. Task Registration
The `@task` decorator registers functions in a global registry:

```python
TASK_REGISTRY = {
    'myapp.tasks.send_email': <function send_email>,
    'myapp.tasks.process_data': <function process_data>,
}
```

### 2. Task Queuing
When you call `.delay()`, the task is saved to `task_queue.json`:

```json
[
  {
    "task": "myapp.tasks.send_email",
    "args": [123],
    "kwargs": {"message": "Welcome!"}
  }
]
```

### 3. Background Processing
The `task_runner()` function runs in a daemon thread and:
- Reads tasks from `task_queue.json`
- Executes them using the registry
- Removes completed tasks from the queue

### 4. Auto-Start
The `TasksConfig.ready()` method starts the worker when Django starts.

## ⚠️ Limitations

| Feature | Status | Notes |
|---------|--------|-------|
| **Concurrency** | ❌ Single worker | Only one task runs at a time |
| **Retries** | ❌ Not implemented | Failed tasks are lost |
| **Scheduling** | ❌ Not implemented | No cron-like functionality |
| **Monitoring** | ❌ Basic logging | No web dashboard |
| **Production** | ⚠️ Limited | File I/O is slower than Redis |

## 🎯 When to Use

### ✅ Good For
- Learning how task queues work
- Small projects with lightweight background jobs
- Development and prototyping
- When you can't install Redis
- Educational projects

### ❌ Not Suitable For
- High-traffic production applications
- Mission-critical tasks requiring reliability
- Complex workflows (chains, chords)
- Applications requiring high concurrency

## 🔄 Migration to Production

For production use, consider:

1. **django-q** - Uses database instead of Redis
2. **huey** - Lightweight, supports file storage
3. **Celery with Redis** - Full-featured solution

## 🛠️ Customization

### Add Task Status Tracking
Modify `storage.py` to include status fields:

```python
task_data = {
    'task': func_name,
    'args': args,
    'kwargs': kwargs,
    'status': 'pending',
    'created_at': time.time()
}
```

### Add Retry Logic
Modify `runner.py` to retry failed tasks:

```python
if task_failed:
    if retry_count < max_retries:
        task_data['retry_count'] = retry_count + 1
        queue.append(task_data)  # Re-queue
```

### Use Database Instead of JSON
Replace `storage.py` with Django ORM models for better reliability.

## 📝 License

This is a demonstration project. Feel free to use and modify as needed.

## 🤝 Contributing

Feel free to submit issues and enhancement requests! 