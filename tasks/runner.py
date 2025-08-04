import time
import importlib
from .storage import load_tasks, save_tasks
from .registry import TASK_REGISTRY

def task_runner():
    """Background thread that processes tasks"""
    print("🔧 Background task runner started...")

    while True:
        queue = load_tasks('task_queue.json')
        if not queue:
            time.sleep(1)
            continue

        # Get first task
        task_data = queue.pop(0)
        task_name = task_data['task']
        args = task_data.get('args', [])
        kwargs = task_data.get('kwargs', {})

        try:
            if task_name in TASK_REGISTRY:
                print(f"🏃 Running task: {task_name}")
                func = TASK_REGISTRY[task_name]
                func(*args, **kwargs)
                print(f"✅ Completed: {task_name}")
            else:
                print(f"❌ Unknown task: {task_name}")
        except Exception as e:
            print(f"💥 Failed {task_name}: {str(e)}")

        # Save updated queue
        save_tasks('task_queue.json', queue)
        time.sleep(0.1)  # Prevent 100% CPU 