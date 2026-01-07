"""
Celery Configuration for RPS CRM
Asynchronous task processing for background jobs
"""

import os
from celery import Celery
from django.conf import settings

# Set the default Django settings module for the 'celery' program.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rps_crm.settings')

app = Celery('rps_crm')

# Using a string here means the worker doesn't have to serialize
# the configuration object to child processes.
app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()

# Configure Celery
app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='Africa/Casablanca',
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30 minutes
    task_soft_time_limit=25 * 60,  # 25 minutes
    worker_prefetch_multiplier=1,
    worker_max_tasks_per_child=1000,
)

# Task routing for different queues
app.conf.task_routes = {
    'apps.reporting.tasks.*': {'queue': 'reporting'},
    'apps.alerts.tasks.*': {'queue': 'alerts'},
    'apps.hr.tasks.*': {'queue': 'hr'},
    'apps.users.tasks.*': {'queue': 'users'},
    'apps.core.tasks.*': {'queue': 'core'},
}

# Beat schedule for periodic tasks
app.conf.beat_schedule = {
    'cleanup-sessions': {
        'task': 'apps.users.tasks.cleanup_expired_sessions',
        'schedule': 60.0,  # Every minute
    },
    'process-alerts': {
        'task': 'apps.alerts.tasks.process_pending_alerts',
        'schedule': 30.0,  # Every 30 seconds
    },
    'generate-reports': {
        'task': 'apps.reporting.tasks.generate_scheduled_reports',
        'schedule': 300.0,  # Every 5 minutes
    },
    'backup-data': {
        'task': 'apps.core.tasks.backup_database',
        'schedule': 3600.0,  # Every hour
    },
    'cleanup-logs': {
        'task': 'apps.core.tasks.cleanup_old_logs',
        'schedule': 86400.0,  # Every day
    },
}

@app.task(bind=True)
def debug_task(self):
    """Debug task to test Celery connectivity"""
    print(f"Debug task executed by worker: {self.request.id}")
    return f"Debug task executed by worker: {self.request.id}"
