# AutoSales - Car Classifieds for Portugal

A minimalistic car classifieds website built with Django + React, featuring multi-language support (Portuguese, English, Russian) and advanced filtering capabilities.

## Features

- 🚗 **Car Listings**: Browse and search for used cars
- 🌍 **Multi-language Support**: Portuguese, English, and Russian
- 🔍 **Advanced Filters**: Filter by brand, price, year, fuel type, transmission, condition, mileage, and location
- 📱 **Responsive Design**: Works perfectly on desktop and mobile devices
- 🎨 **Minimalistic UI**: Clean, modern design focused on usability
- ⚡ **Fast Performance**: Optimized for quick loading and smooth interactions

## Technology Stack

### Backend
- **Django 4.2.7** - Web framework
- **Django REST Framework** - API development
- **PostgreSQL** - Database (with SQLite fallback for development)
- **Django Filter** - Advanced filtering
- **Django CORS Headers** - CORS support

### Frontend
- **React 18** - UI library
- **React i18next** - Internationalization
- **Axios** - HTTP client
- **Tailwind CSS** - Styling

## Quick Start

### Using Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd autosales
   ```

2. **Start with Docker Compose**
   ```bash
   docker-compose up --build
   ```

3. **Access the application**
   - Open http://localhost:8000 in your browser
   - Admin panel: http://localhost:8000/admin (admin/admin123)

### Manual Setup

1. **Backend Setup**
   ```bash
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

   # Install dependencies
   pip install -r requirements.txt

   # Run migrations
   python manage.py migrate

   # Create superuser
   python manage.py createsuperuser

   # Populate with sample data
   python manage.py populate_data

   # Start Django server
   python manage.py runserver
   ```

2. **Frontend Setup** (Optional - for development)
   ```bash
   # Install Node.js dependencies
   npm install

   # Start React development server
   npm start
   ```

## Usage

### For Car Buyers

1. **Browse Cars**: Visit the homepage to see all available cars
2. **Use Filters**: Refine your search using the comprehensive filter options
3. **View Details**: Click on any car to see detailed information
4. **Contact Seller**: Use the provided contact information to reach out to sellers

### For Car Sellers

1. **Create Account**: Register for a new account
2. **Add Listing**: Use the "Sell Car" button to create a new listing
3. **Upload Photos**: Add multiple photos of your car
4. **Manage Listings**: Edit or deactivate your listings as needed

### Language Support

- **English**: Default language, perfect for international users
- **Português**: Native language support for Portuguese users
- **Русский**: Russian language support for Russian-speaking community

## API Endpoints

- `GET /api/cars/` - List all cars with filtering
- `GET /api/cars/{id}/` - Get car details
- `POST /api/cars/` - Create new car listing (authenticated)
- `GET /api/brands/` - List all car brands
- `GET /api/fuel-types/` - List all fuel types

### Filtering Parameters

- `brand` - Filter by car brand
- `min_price` / `max_price` - Price range
- `min_year` / `max_year` - Year range
- `fuel_type` - Fuel type (gasoline, diesel, hybrid, etc.)
- `transmission` - Transmission type
- `condition` - Car condition
- `max_mileage` - Maximum mileage
- `location` - Location search
- `search` - General search term

## Development

### Project Structure

```
autosales/
├── autosales/          # Django project settings
├── cars/               # Cars app (models, views, API)
├── frontend/           # Frontend app (Django templates)
├── src/                # React frontend source
├── templates/          # Django templates
├── locale/             # Translation files
├── static/             # Static files
└── media/              # Media files (car images)
```

### Adding New Languages

1. Add language to `LANGUAGES` in `settings.py`
2. Create translation files in `locale/{language_code}/LC_MESSAGES/`
3. Run `python manage.py makemessages -l {language_code}`
4. Translate the `.po` files
5. Run `python manage.py compilemessages`

### Customizing the Design

The design uses Tailwind CSS classes. To customize:

1. Modify the CSS classes in templates and React components
2. Update the color scheme in the gradient definitions
3. Adjust responsive breakpoints as needed

## Deployment

### Production Settings

1. Set `DEBUG=False` in environment variables
2. Configure proper `ALLOWED_HOSTS`
3. Set up a production database (PostgreSQL recommended)
4. Configure static file serving
5. Set up media file storage (AWS S3 recommended for production)

### Environment Variables

```bash
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgres://user:password@host:port/database
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, email info@autosales.pt or create an issue in the repository.

---

**Built with ❤️ for the Portuguese car market**
