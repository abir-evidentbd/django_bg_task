import json
import os
from threading import Lock

# File paths
TASK_QUEUE_FILE = 'task_queue.json'
RUNNING_FILE = 'task_running.json'
LOCK = Lock()

# Initialize files if not exist
def _init_files():
    for file in [TASK_QUEUE_FILE, RUNNING_FILE]:
        if not os.path.exists(file):
            with open(file, 'w') as f:
                json.dump([], f)

def load_tasks(filename):
    _init_files()
    with LOCK:
        try:
            with open(filename, 'r') as f:
                return json.load(f)
        except:
            return []

def save_tasks(filename, tasks):
    with LOCK:
        with open(filename, 'w') as f:
            json.dump(tasks, f, indent=2) 