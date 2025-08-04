# Quick Reference Card - Django Background Tasks

## 🚀 Quick Start

```bash
# Test the system
python3 test_all_tasks.py

# Run JSON demonstration
python3 demo_json_storage.py
```

## 📝 Basic Usage

### 1. Create a Task
```python
from tasks.registry import task

@task
def my_task(param1, param2="default"):
    print(f"Processing {param1}")
    # Your work here
```

### 2. Use .delay()
```python
# Queue the task
my_task.delay("value1", param2="value2")
```

## 🔧 Common Patterns

### Email Sending
```python
@task
def send_email(to_email, subject, message):
    print(f"📧 Sending to {to_email}: {subject}")
    # Your email logic here

send_email.delay("user@example.com", "Welcome", "Hello!")
```

### Database Operations
```python
@task
def process_user_data(user_id):
    user = User.objects.get(id=user_id)
    # Process user data
    print(f"Processed user {user.username}")

process_user_data.delay(123)
```

### File Processing
```python
@task
def backup_file(file_path):
    print(f"💾 Backing up {file_path}")
    # Backup logic here

backup_file.delay("/path/to/file.txt")
```

## 📍 Where to Use .delay()

### In Views
```python
def my_view(request):
    my_task.delay(param="value")
    return HttpResponse("Task queued!")
```

### In Models
```python
def save(self, *args, **kwargs):
    super().save(*args, **kwargs)
    if self.pk is None:  # New object
        send_welcome_email.delay(self.email)
```

### In Signals
```python
@receiver(post_save, sender=MyModel)
def handle_creation(sender, instance, created, **kwargs):
    if created:
        process_new_item.delay(instance.id)
```

## ⚠️ Limitations

| Feature | Status | Alternative |
|---------|--------|-------------|
| Return values | ❌ No | Store in database |
| Task status | ❌ No | Use Django models |
| Task chaining | ❌ No | Manual coordination |
| Retries | ❌ No | Manual retry logic |
| Scheduling | ❌ No | Cron + .delay() |

## 🔍 Troubleshooting

### Task Not Running?
```bash
# Check if worker started
python3 test_bgtask.py

# Check JSON files
cat task_queue.json
```

### Import Error?
```python
# Make sure you have:
from tasks.registry import task

# And app is in INSTALLED_APPS
INSTALLED_APPS = ['myapp', 'tasks']
```

### Directory Issues?
```bash
# Rename directory to remove spaces
mv "app testing" app_testing
```

## 📋 Best Practices

1. **Keep tasks simple** - One task, one purpose
2. **Handle errors** - Wrap in try-catch
3. **Use meaningful names** - `send_email` not `task1`
4. **Test thoroughly** - Use provided test scripts
5. **Monitor JSON files** - Check file sizes

## 🎯 When to Use

✅ **Good for:**
- Learning background tasks
- Small projects
- Prototyping
- When Redis isn't available

❌ **Not for:**
- High-traffic production
- Mission-critical tasks
- Complex workflows
- High concurrency needs

## 🔄 Migration Path

For production, consider:
1. **django-q** - Database-based
2. **huey** - Lightweight
3. **Celery** - Full-featured

---

**Remember:** This system is for learning and small projects. The `.delay()` method queues tasks in JSON files and processes them in the background automatically when you run `python manage.py runserver`. 