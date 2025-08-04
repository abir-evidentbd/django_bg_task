from django.apps import AppConfig
import threading
import os
from .runner import task_runner

class TasksConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'tasks'

    def ready(self):
        """Start background worker when Django starts"""
        if self._is_worker_needed():
            thread = threading.Thread(target=task_runner, daemon=True)
            thread.start()

    def _is_worker_needed(self):
        """Avoid duplicate workers in runserver reload"""
        return os.environ.get('RUN_MAIN') == 'true' or \
               'gunicorn' in os.environ.get('SERVER_SOFTWARE', '') 