#!/bin/bash
set -e

# Ensure the migrations directory exists
mkdir -p myproject/migrations
touch myproject/migrations/__init__.py

# Force create and apply migrations (not recommended for production, but for development it's fine)
echo "Applying migrations..."
python manage.py migrate --no-input

# Collect static files (only needed if serving static files in production)
echo "Collecting static files..."
python manage.py collectstatic --no-input

# Create a superuser if it doesn't exist
echo "Checking for superuser..."
echo "import os; \
      from django.contrib.auth import get_user_model; \
      User = get_user_model(); \
      User.objects.filter(is_superuser=True).exists() or \
      User.objects.create_superuser('admin', 'admin@example.com', os.getenv('ADMIN_PASSWORD'))" | python manage.py shell


# Decode SSL certificate and key from Base64 and write to files
#echo "Decoding SSL certificate and key..."
#echo "$SSL_CERT" | base64 -d > selfsigned.crt
#echo "$SSL_KEY" | base64 -d > selfsigned.key

# Validate SSL files
# if ! openssl x509 -in selfsigned.crt -noout 2>/dev/null; then
  # echo "Invalid SSL certificate!" >&2
  # exit 1
# fi

# if ! openssl rsa -in selfsigned.key -check 2>/dev/null; then
  # echo "Invalid SSL key!" >&2
  # exit 1
# fi

# Set permissions
#chmod 644 selfsigned.crt
#chmod 600 selfsigned.key

# Start uWSGI with HTTPS
echo "Starting uWSGI..."
exec uwsgi \
  --https 0.0.0.0:8000,selfsigned.crt,selfsigned.key \
  --chdir /app \
  --module myproject.wsgi:application \
  --master \
  --processes 4 \
  --static-map /static=/app/staticfiles
  
# Start the Django server
exec python manage.py runserver 0.0.0.0:8000

