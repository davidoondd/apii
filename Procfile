web: gunicorn rps_crm.wsgi:application --bind 0.0.0.0:$PORT --workers 4 --timeout 120
worker: celery -A rps_crm worker --loglevel=info --concurrency=2
beat: celery -A rps_crm beat --loglevel=info
