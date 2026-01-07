#!/bin/bash

# Railway startup script
echo "Starting RPS CRM on Railway..."

# Run migrations
echo "Running database migrations..."
python manage.py migrate --noinput

# Create superuser if it doesn't exist
echo "Checking for superuser..."
python manage.py shell << EOF
from apps.users.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(
        username='admin',
        email='admin@rpscrm.ma',
        password='ChangeMe123!@#',
        role='ADMIN_TECH'
    )
    print('Superuser created: admin / ChangeMe123!@#')
else:
    print('Superuser already exists')
EOF

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput

echo "Startup complete!"
