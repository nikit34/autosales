#!/bin/bash

echo "🚗 Starting AutoSales..."

# Wait for database to be ready
echo "⏳ Waiting for database to be ready..."
sleep 10

echo "✅ Database should be ready!"

# Make migrations
echo "📝 Creating migrations..."
python manage.py makemigrations

# Apply migrations
echo "🗄️  Applying migrations..."
python manage.py migrate

# Create superuser if it doesn't exist
echo "👤 Creating superuser..."
python manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser created: admin/admin123')
else:
    print('Superuser already exists')
"

# Populate with sample data
echo "📊 Populating database with sample data..."
python manage.py populate_data

# Collect static files
echo "📁 Collecting static files..."
python manage.py collectstatic --noinput

# Start server
echo "🚀 Starting server..."
gunicorn autosales.wsgi:application --bind 0.0.0.0:8000
