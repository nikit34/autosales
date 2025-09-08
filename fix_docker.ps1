# Fix Docker setup for AutoSales
Write-Host "🔧 Fixing Docker setup for AutoSales..." -ForegroundColor Green

# Stop and remove existing containers
Write-Host "🛑 Stopping existing containers..." -ForegroundColor Yellow
docker-compose down

# Remove old images to force rebuild
Write-Host "🗑️  Removing old images..." -ForegroundColor Yellow
docker-compose down --rmi all

# Rebuild and start
Write-Host "🔨 Rebuilding and starting containers..." -ForegroundColor Yellow
docker-compose up --build

Write-Host "✅ Done! The application should now be running at http://localhost:8000" -ForegroundColor Green
