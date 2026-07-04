#!/usr/bin/env bash
set -e

pip install --break-system-packages -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input

# Create superuser on first deploy if env vars are provided.
# Set DJANGO_SUPERUSER_USERNAME / EMAIL / PASSWORD in Vercel dashboard.
if [ -n "$DJANGO_SUPERUSER_USERNAME" ]; then
  python manage.py createsuperuser --noinput || true
fi
