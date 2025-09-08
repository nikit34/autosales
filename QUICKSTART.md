# 🚗 AutoSales - Quick Start Guide

## 🚀 Fastest Way to Get Started

### Option 1: Local Development (Recommended)
```bash
python run_local.py
```
This script will:
- Create virtual environment
- Install all dependencies
- Set up SQLite database
- Create admin user (admin/admin123)
- Populate with sample data
- Start the development server

### Option 1b: Docker (If you prefer containers)
```bash
docker-compose up --build
```

### Option 2: Manual Setup
```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py migrate

# 5. Create superuser
python manage.py createsuperuser

# 6. Populate with sample data
python manage.py populate_data

# 7. Start server
python manage.py runserver
```

## 🌐 Access Points

- **Main Website**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin (admin/admin123)
- **API**: http://localhost:8000/api/cars/

## 🌍 Language Support

The website supports 3 languages:
- 🇺🇸 English (default)
- 🇵🇹 Português
- 🇷🇺 Русский

Switch languages using the dropdown in the top-right corner.

## 🔍 Features

- **Advanced Filtering**: Filter by brand, price, year, fuel type, transmission, condition, mileage, location
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Multi-language**: Full localization support
- **Modern UI**: Clean, minimalistic design
- **Fast Search**: Optimized for quick results

## 📱 Mobile-Friendly

The website is fully responsive and works great on:
- 📱 Mobile phones
- 📱 Tablets
- 💻 Desktop computers

## 🛠️ Development

### Adding New Cars
1. Go to http://localhost:8000/admin
2. Login with admin/admin123
3. Click "Cars" → "Add Car"
4. Fill in the details and save

### Customizing
- **Colors**: Edit CSS in `src/App.css` and `templates/frontend/index.html`
- **Languages**: Add translations in `locale/` directory
- **Filters**: Modify `cars/filters.py`
- **API**: Update `cars/views.py` and `cars/serializers.py`

## 🐛 Troubleshooting

### Common Issues

1. **Docker database errors (no such table: cars_brand)**
   ```bash
   # Stop containers and rebuild
   docker-compose down
   docker-compose up --build
   
   # Or use the fix script:
   # Windows:
   .\fix_docker.ps1
   # Linux/Mac:
   ./fix_docker.sh
   ```

2. **Port already in use**
   ```bash
   python manage.py runserver 8001
   ```

3. **Database errors (manual setup)**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Static files not loading**
   ```bash
   python manage.py collectstatic
   ```

5. **Permission errors (Linux/Mac)**
   ```bash
   chmod +x run.py
   chmod +x fix_docker.sh
   ```

6. **Docker build fails**
   ```bash
   # Clean everything and rebuild
   docker system prune -a
   docker-compose up --build
   ```

## 📞 Support

If you encounter any issues:
1. Check the console output for error messages
2. Make sure all dependencies are installed
3. Try running `python manage.py check` to verify Django setup
4. Check the README.md for detailed documentation

## 🎯 Perfect For

- **Expats in Portugal** looking for affordable cars
- **Portuguese residents** wanting to buy/sell cars
- **Russian speakers** in Portugal
- **Anyone** looking for a reliable car classifieds platform

---

**Happy car hunting! 🚗✨**
