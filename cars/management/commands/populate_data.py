from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from cars.models import Brand, FuelType, Car, CarImage


class Command(BaseCommand):
    help = 'Populate database with sample data'

    def handle(self, *args, **options):
        # Create superuser if doesn't exist
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Created superuser: admin/admin123'))

        # Create brands
        brands_data = [
            {'name': 'Volkswagen', 'country': 'Germany'},
            {'name': 'BMW', 'country': 'Germany'},
            {'name': 'Mercedes-Benz', 'country': 'Germany'},
            {'name': 'Audi', 'country': 'Germany'},
            {'name': 'Ford', 'country': 'USA'},
            {'name': 'Opel', 'country': 'Germany'},
            {'name': 'Renault', 'country': 'France'},
            {'name': 'Peugeot', 'country': 'France'},
            {'name': 'Citroën', 'country': 'France'},
            {'name': 'Fiat', 'country': 'Italy'},
            {'name': 'Seat', 'country': 'Spain'},
            {'name': 'Skoda', 'country': 'Czech Republic'},
            {'name': 'Toyota', 'country': 'Japan'},
            {'name': 'Honda', 'country': 'Japan'},
            {'name': 'Nissan', 'country': 'Japan'},
            {'name': 'Hyundai', 'country': 'South Korea'},
            {'name': 'Kia', 'country': 'South Korea'},
        ]

        for brand_data in brands_data:
            brand, created = Brand.objects.get_or_create(
                name=brand_data['name'],
                defaults={'country': brand_data['country']}
            )
            if created:
                self.stdout.write(f'Created brand: {brand.name}')

        # Create fuel types
        fuel_types_data = [
            {'name': 'Gasoline', 'name_pt': 'Gasolina', 'name_ru': 'Бензин'},
            {'name': 'Diesel', 'name_pt': 'Gasóleo', 'name_ru': 'Дизель'},
            {'name': 'Hybrid', 'name_pt': 'Híbrido', 'name_ru': 'Гибрид'},
            {'name': 'Electric', 'name_pt': 'Elétrico', 'name_ru': 'Электрический'},
            {'name': 'LPG', 'name_pt': 'GPL', 'name_ru': 'ГБО'},
        ]

        for fuel_data in fuel_types_data:
            fuel_type, created = FuelType.objects.get_or_create(
                name=fuel_data['name'],
                defaults={
                    'name_pt': fuel_data['name_pt'],
                    'name_ru': fuel_data['name_ru']
                }
            )
            if created:
                self.stdout.write(f'Created fuel type: {fuel_type.name}')

        # Create sample cars
        admin_user = User.objects.get(username='admin')
        brands = Brand.objects.all()
        fuel_types = FuelType.objects.all()

        sample_cars = [
            {
                'brand': 'Volkswagen',
                'model': 'Golf',
                'year': 2018,
                'price': 15000,
                'mileage': 45000,
                'fuel_type': 'Gasoline',
                'transmission': 'manual',
                'condition': 'excellent',
                'description': 'Well maintained family car, perfect for city driving and weekend trips.',
                'location': 'Lisbon',
                'phone': '+351 912 345 678',
                'email': 'seller1@example.com'
            },
            {
                'brand': 'BMW',
                'model': '320d',
                'year': 2016,
                'price': 22000,
                'mileage': 78000,
                'fuel_type': 'Diesel',
                'transmission': 'automatic',
                'condition': 'good',
                'description': 'Luxury sedan with excellent fuel economy. Full service history.',
                'location': 'Porto',
                'phone': '+351 923 456 789',
                'email': 'seller2@example.com'
            },
            {
                'brand': 'Toyota',
                'model': 'Corolla',
                'year': 2020,
                'price': 18000,
                'mileage': 25000,
                'fuel_type': 'Hybrid',
                'transmission': 'automatic',
                'condition': 'excellent',
                'description': 'Eco-friendly hybrid car, very low fuel consumption.',
                'location': 'Braga',
                'phone': '+351 934 567 890',
                'email': 'seller3@example.com'
            },
            {
                'brand': 'Ford',
                'model': 'Focus',
                'year': 2017,
                'price': 12000,
                'mileage': 65000,
                'fuel_type': 'Gasoline',
                'transmission': 'manual',
                'condition': 'good',
                'description': 'Reliable hatchback, great for young drivers.',
                'location': 'Coimbra',
                'phone': '+351 945 678 901',
                'email': 'seller4@example.com'
            },
            {
                'brand': 'Renault',
                'model': 'Clio',
                'year': 2019,
                'price': 9500,
                'mileage': 32000,
                'fuel_type': 'Gasoline',
                'transmission': 'manual',
                'condition': 'excellent',
                'description': 'Small city car, perfect for urban driving.',
                'location': 'Aveiro',
                'phone': '+351 956 789 012',
                'email': 'seller5@example.com'
            },
            {
                'brand': 'Mercedes-Benz',
                'model': 'C-Class',
                'year': 2015,
                'price': 25000,
                'mileage': 95000,
                'fuel_type': 'Diesel',
                'transmission': 'automatic',
                'condition': 'good',
                'description': 'Premium sedan with leather interior and advanced features.',
                'location': 'Faro',
                'phone': '+351 967 890 123',
                'email': 'seller6@example.com'
            },
            {
                'brand': 'Audi',
                'model': 'A3',
                'year': 2018,
                'price': 20000,
                'mileage': 55000,
                'fuel_type': 'Gasoline',
                'transmission': 'automatic',
                'condition': 'excellent',
                'description': 'Sporty compact car with quattro all-wheel drive.',
                'location': 'Setúbal',
                'phone': '+351 978 901 234',
                'email': 'seller7@example.com'
            },
            {
                'brand': 'Peugeot',
                'model': '308',
                'year': 2017,
                'price': 14000,
                'mileage': 70000,
                'fuel_type': 'Diesel',
                'transmission': 'manual',
                'condition': 'good',
                'description': 'Comfortable family car with good fuel efficiency.',
                'location': 'Viseu',
                'phone': '+351 989 012 345',
                'email': 'seller8@example.com'
            },
            {
                'brand': 'Hyundai',
                'model': 'i30',
                'year': 2019,
                'price': 16000,
                'mileage': 40000,
                'fuel_type': 'Gasoline',
                'transmission': 'manual',
                'condition': 'excellent',
                'description': 'Modern hatchback with 5-year warranty remaining.',
                'location': 'Leiria',
                'phone': '+351 990 123 456',
                'email': 'seller9@example.com'
            },
            {
                'brand': 'Nissan',
                'model': 'Qashqai',
                'year': 2016,
                'price': 17000,
                'mileage': 80000,
                'fuel_type': 'Diesel',
                'transmission': 'manual',
                'condition': 'good',
                'description': 'SUV crossover, perfect for family adventures.',
                'location': 'Évora',
                'phone': '+351 901 234 567',
                'email': 'seller10@example.com'
            }
        ]

        for car_data in sample_cars:
            brand = Brand.objects.get(name=car_data['brand'])
            fuel_type = FuelType.objects.get(name=car_data['fuel_type'])
            
            car, created = Car.objects.get_or_create(
                brand=brand,
                model=car_data['model'],
                year=car_data['year'],
                defaults={
                    'owner': admin_user,
                    'price': car_data['price'],
                    'mileage': car_data['mileage'],
                    'fuel_type': fuel_type,
                    'transmission': car_data['transmission'],
                    'condition': car_data['condition'],
                    'description': car_data['description'],
                    'location': car_data['location'],
                    'phone': car_data['phone'],
                    'email': car_data['email']
                }
            )
            if created:
                self.stdout.write(f'Created car: {car.brand.name} {car.model} ({car.year})')

        self.stdout.write(self.style.SUCCESS('Successfully populated database with sample data'))
