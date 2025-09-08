#!/bin/bash

echo "🔧 Fixing Docker setup for AutoSales..."

# Stop and remove existing containers
echo "🛑 Stopping existing containers..."
docker-compose down

# Remove old images to force rebuild
echo "🗑️  Removing old images..."
docker-compose down --rmi all

# Rebuild and start
echo "🔨 Rebuilding and starting containers..."
docker-compose up --build

echo "✅ Done! The application should now be running at http://localhost:8000"
