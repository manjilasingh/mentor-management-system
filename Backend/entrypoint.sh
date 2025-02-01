#!/bin/bash
set -e

# Start server
exec python manage.py runserver 0.0.0.0:8000
exec python manage.py migrate
