from .storage import load_tasks, save_tasks
import importlib
import threading
import time
import os

# Global registry
TASK_REGISTRY = {}

def task(func):
    """Decorator to register a function as a background task"""
    func_name = f"{func.__module__}.{func.__name__}"
    TASK_REGISTRY[func_name] = func

    def delay(*args, **kwargs):
        task_data = {
            'task': func_name,
            'args': args,
            'kwargs': kwargs
        }
        queue = load_tasks('task_queue.json')
        queue.append(task_data)
        save_tasks('task_queue.json', queue)

    func.delay = delay
    return func 