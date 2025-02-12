#!/bin/bash
set -e

# Ensure the migrations directory exists
mkdir -p myproject/migrations
touch myproject/migrations/__init__.py

# Force create and apply migrations (not recommended for production, but for development it's fine)
echo "Creating migrations..."
python manage.py makemigrations myproject
echo "Applying migrations..."
python manage.py migrate --no-input

# Create a superuser if it doesn't exist
echo "Checking for superuser..."
echo "from django.contrib.auth import get_user_model; \
      User = get_user_model(); \
      User.objects.filter(is_superuser=True).exists() or \
      User.objects.create_superuser('admin', 'admin@example.com', 'adminpassword')" | python manage.py shell

# Start the Django server
exec python manage.py runserver 0.0.0.0:8000

