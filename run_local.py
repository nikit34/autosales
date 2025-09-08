#!/usr/bin/env python
"""
Local development setup for AutoSales (without Docker)
"""
import os
import sys
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"Error: {e.stderr}")
        return False

def main():
    """Main function to set up and run the project locally"""
    print("🚗 AutoSales - Local Development Setup")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("manage.py").exists():
        print("❌ Please run this script from the project root directory")
        sys.exit(1)
    
    # Set environment variables for local development
    os.environ['USE_SQLITE'] = 'True'
    os.environ['DEBUG'] = 'True'
    os.environ['SECRET_KEY'] = 'dev-secret-key-123'
    
    # Check if virtual environment exists
    venv_path = Path("venv")
    if not venv_path.exists():
        print("📦 Creating virtual environment...")
        if not run_command("python -m venv venv", "Creating virtual environment"):
            sys.exit(1)
    
    # Determine the correct python executable
    if os.name == 'nt':  # Windows
        python_exe = "venv\\Scripts\\python.exe"
        pip_exe = "venv\\Scripts\\pip.exe"
    else:  # Unix/Linux/MacOS
        python_exe = "venv/bin/python"
        pip_exe = "venv/bin/pip"
    
    # Install requirements
    if not run_command(f"{pip_exe} install -r requirements.txt", "Installing Python dependencies"):
        sys.exit(1)
    
    # Make migrations
    if not run_command(f"{python_exe} manage.py makemigrations", "Creating database migrations"):
        print("⚠️  Migration creation failed, but continuing...")
    
    # Run migrations
    if not run_command(f"{python_exe} manage.py migrate", "Running database migrations"):
        sys.exit(1)
    
    # Create superuser if it doesn't exist
    print("\n🔐 Checking for superuser...")
    try:
        result = subprocess.run(f"{python_exe} manage.py shell -c \"from django.contrib.auth.models import User; print('admin' if User.objects.filter(username='admin').exists() else 'no_admin')\"", 
                              shell=True, capture_output=True, text=True)
        if "no_admin" in result.stdout:
            print("👤 Creating superuser (admin/admin123)...")
            subprocess.run(f"echo admin | {python_exe} manage.py createsuperuser --username admin --email admin@example.com --noinput", 
                          shell=True)
            subprocess.run(f"{python_exe} manage.py shell -c \"from django.contrib.auth.models import User; u = User.objects.get(username='admin'); u.set_password('admin123'); u.save()\"", 
                          shell=True)
            print("✅ Superuser created: admin/admin123")
        else:
            print("✅ Superuser already exists")
    except:
        print("⚠️  Could not check/create superuser")
    
    # Populate with sample data
    if not run_command(f"{python_exe} manage.py populate_data", "Populating database with sample data"):
        print("⚠️  Sample data population failed, but continuing...")
    
    # Collect static files
    if not run_command(f"{python_exe} manage.py collectstatic --noinput", "Collecting static files"):
        print("⚠️  Static files collection failed, but continuing...")
    
    print("\n🎉 Local setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Start the development server:")
    print(f"   {python_exe} manage.py runserver")
    print("\n2. Open your browser and go to:")
    print("   http://localhost:8000")
    print("\n3. Admin panel:")
    print("   http://localhost:8000/admin")
    print("   Username: admin")
    print("   Password: admin123")
    
    # Ask if user wants to start the server
    try:
        start_server = input("\n🚀 Start the development server now? (y/n): ").lower().strip()
        if start_server in ['y', 'yes']:
            print("\n🚀 Starting development server...")
            print("Press Ctrl+C to stop the server")
            subprocess.run(f"{python_exe} manage.py runserver", shell=True)
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except:
        print("\n👋 Setup complete! Run the server manually when ready.")

if __name__ == "__main__":
    main()
