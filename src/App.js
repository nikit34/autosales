import React, { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';
import axios from 'axios';
import './App.css';

function App() {
  const { t, i18n } = useTranslation();
  const [cars, setCars] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filters, setFilters] = useState({
    brand: '',
    minPrice: '',
    maxPrice: '',
    minYear: '',
    maxYear: '',
    fuelType: '',
    transmission: '',
    condition: '',
    maxMileage: '',
    location: ''
  });
  const [brands, setBrands] = useState([]);
  const [fuelTypes, setFuelTypes] = useState([]);

  useEffect(() => {
    loadCars();
    loadBrands();
    loadFuelTypes();
  }, []);

  const loadCars = async () => {
    try {
      setLoading(true);
      const response = await axios.get('/api/cars/');
      setCars(response.data.results || []);
    } catch (error) {
      console.error('Error loading cars:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadBrands = async () => {
    try {
      const response = await axios.get('/api/brands/');
      setBrands(response.data);
    } catch (error) {
      console.error('Error loading brands:', error);
    }
  };

  const loadFuelTypes = async () => {
    try {
      const response = await axios.get('/api/fuel-types/');
      setFuelTypes(response.data);
    } catch (error) {
      console.error('Error loading fuel types:', error);
    }
  };

  const handleFilterChange = (key, value) => {
    setFilters(prev => ({
      ...prev,
      [key]: value
    }));
  };

  const applyFilters = async () => {
    try {
      setLoading(true);
      const params = new URLSearchParams();
      Object.entries(filters).forEach(([key, value]) => {
        if (value) {
          params.append(key, value);
        }
      });
      
      const response = await axios.get(`/api/cars/?${params.toString()}`);
      setCars(response.data.results || []);
    } catch (error) {
      console.error('Error applying filters:', error);
    } finally {
      setLoading(false);
    }
  };

  const changeLanguage = (lng) => {
    i18n.changeLanguage(lng);
  };

  const formatPrice = (price) => {
    return new Intl.NumberFormat('pt-PT', {
      style: 'currency',
      currency: 'EUR'
    }).format(price);
  };

  const formatMileage = (mileage) => {
    return new Intl.NumberFormat('pt-PT').format(mileage);
  };

  return (
    <div className="App">
      {/* Navigation */}
      <nav className="bg-white shadow-lg">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <h1 className="text-2xl font-bold text-gray-900">AutoSales</h1>
              </div>
            </div>
            <div className="flex items-center space-x-4">
              {/* Language Switcher */}
              <div className="relative">
                <select 
                  value={i18n.language} 
                  onChange={(e) => changeLanguage(e.target.value)}
                  className="bg-white border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                >
                  <option value="en">English</option>
                  <option value="pt">Português</option>
                  <option value="ru">Русский</option>
                </select>
              </div>
              <button className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700 transition duration-300">
                <i className="fas fa-plus mr-2"></i>{t('sellCar')}
              </button>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <div className="gradient-bg text-white py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-4xl md:text-6xl font-bold mb-6">{t('findPerfectCar')}</h2>
          <p className="text-xl md:text-2xl mb-8 opacity-90">{t('affordableVehicles')}</p>
          
          {/* Search Bar */}
          <div className="max-w-4xl mx-auto">
            <div className="bg-white rounded-lg p-6 shadow-2xl">
              <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">{t('brand')}</label>
                  <select 
                    value={filters.brand}
                    onChange={(e) => handleFilterChange('brand', e.target.value)}
                    className="w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">{t('allBrands')}</option>
                    {brands.map(brand => (
                      <option key={brand.id} value={brand.id}>{brand.name}</option>
                    ))}
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">{t('priceRange')}</label>
                  <select 
                    value={filters.maxPrice}
                    onChange={(e) => {
                      const value = e.target.value;
                      if (value === '2000') {
                        handleFilterChange('maxPrice', '2000');
                        handleFilterChange('minPrice', '0');
                      } else if (value === '5000') {
                        handleFilterChange('maxPrice', '5000');
                        handleFilterChange('minPrice', '2000');
                      } else if (value === '10000') {
                        handleFilterChange('maxPrice', '10000');
                        handleFilterChange('minPrice', '5000');
                      } else if (value === '10000+') {
                        handleFilterChange('minPrice', '10000');
                        handleFilterChange('maxPrice', '');
                      } else {
                        handleFilterChange('minPrice', '');
                        handleFilterChange('maxPrice', '');
                      }
                    }}
                    className="w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">{t('anyPrice')}</option>
                    <option value="2000">€0 - €2,000</option>
                    <option value="5000">€2,000 - €5,000</option>
                    <option value="10000">€5,000 - €10,000</option>
                    <option value="10000+">€10,000+</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">{t('year')}</label>
                  <select 
                    value={filters.minYear}
                    onChange={(e) => {
                      const value = e.target.value;
                      if (value === '2020') {
                        handleFilterChange('minYear', '2020');
                        handleFilterChange('maxYear', '');
                      } else if (value === '2015') {
                        handleFilterChange('minYear', '2015');
                        handleFilterChange('maxYear', '2019');
                      } else if (value === '2010') {
                        handleFilterChange('minYear', '2010');
                        handleFilterChange('maxYear', '2014');
                      } else if (value === '2005') {
                        handleFilterChange('minYear', '2005');
                        handleFilterChange('maxYear', '2009');
                      } else {
                        handleFilterChange('minYear', '');
                        handleFilterChange('maxYear', '');
                      }
                    }}
                    className="w-full border border-gray-300 rounded-md px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">{t('anyYear')}</option>
                    <option value="2020">2020+</option>
                    <option value="2015">2015-2019</option>
                    <option value="2010">2010-2014</option>
                    <option value="2005">2005-2009</option>
                  </select>
                </div>
                <div className="flex items-end">
                  <button 
                    onClick={applyFilters}
                    className="w-full bg-blue-600 text-white px-6 py-2 rounded-md hover:bg-blue-700 transition duration-300"
                  >
                    <i className="fas fa-search mr-2"></i>{t('search')}
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Filters */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-8">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">{t('refineSearch')}</h3>
          <div className="grid grid-cols-1 md:grid-cols-6 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">{t('fuelType')}</label>
              <select 
                value={filters.fuelType}
                onChange={(e) => handleFilterChange('fuelType', e.target.value)}
                className="w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              >
                <option value="">{t('allTypes')}</option>
                {fuelTypes.map(fuelType => (
                  <option key={fuelType.id} value={fuelType.id}>
                    {i18n.language === 'pt' ? fuelType.name_pt : 
                     i18n.language === 'ru' ? fuelType.name_ru : fuelType.name}
                  </option>
                ))}
              </select>
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">{t('transmission')}</label>
              <select 
                value={filters.transmission}
                onChange={(e) => handleFilterChange('transmission', e.target.value)}
                className="w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              >
                <option value="">{t('allTypes')}</option>
                <option value="manual">{t('manual')}</option>
                <option value="automatic">{t('automatic')}</option>
                <option value="semi_automatic">{t('semiAutomatic')}</option>
              </select>
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">{t('condition')}</label>
              <select 
                value={filters.condition}
                onChange={(e) => handleFilterChange('condition', e.target.value)}
                className="w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              >
                <option value="">{t('allConditions')}</option>
                <option value="excellent">{t('excellent')}</option>
                <option value="good">{t('good')}</option>
                <option value="fair">{t('fair')}</option>
                <option value="poor">{t('poor')}</option>
              </select>
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">{t('maxMileage')}</label>
              <input 
                type="number" 
                placeholder={t('mileagePlaceholder')}
                value={filters.maxMileage}
                onChange={(e) => handleFilterChange('maxMileage', e.target.value)}
                className="w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">{t('location')}</label>
              <input 
                type="text" 
                placeholder={t('locationPlaceholder')}
                value={filters.location}
                onChange={(e) => handleFilterChange('location', e.target.value)}
                className="w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div className="flex items-end">
              <button 
                onClick={applyFilters}
                className="w-full bg-gray-600 text-white px-4 py-2 rounded-md hover:bg-gray-700 transition duration-300"
              >
                <i className="fas fa-filter mr-2"></i>{t('applyFilters')}
              </button>
            </div>
          </div>
        </div>

        {/* Results */}
        {loading ? (
          <div className="text-center py-8">
            <i className="fas fa-spinner fa-spin text-4xl text-blue-600 loading-spinner"></i>
            <p className="mt-4 text-gray-600">{t('loadingCars')}</p>
          </div>
        ) : cars.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {cars.map(car => (
              <div key={car.id} className="bg-white rounded-lg shadow-md overflow-hidden card-hover">
                <div className="relative">
                  <img 
                    src={car.primary_image ? car.primary_image.image : '/static/images/no-image.jpg'} 
                    alt={`${car.brand.name} ${car.model}`} 
                    className="w-full h-48 object-cover"
                    onError={(e) => {
                      e.target.src = '/static/images/no-image.jpg';
                    }}
                  />
                  <div className="absolute top-2 right-2 bg-green-500 text-white px-2 py-1 rounded text-sm font-semibold">
                    {t(car.condition)}
                  </div>
                </div>
                <div className="p-4">
                  <h3 className="text-lg font-semibold text-gray-900 mb-2">
                    {car.brand.name} {car.model}
                  </h3>
                  <div className="flex justify-between items-center mb-2">
                    <span className="text-2xl font-bold text-blue-600">
                      {formatPrice(car.price)}
                    </span>
                    <span className="text-sm text-gray-500">{car.year}</span>
                  </div>
                  <div className="text-sm text-gray-600 space-y-1">
                    <div>
                      <i className="fas fa-tachometer-alt mr-2"></i>
                      {formatMileage(car.mileage)} km
                    </div>
                    <div>
                      <i className="fas fa-gas-pump mr-2"></i>
                      {i18n.language === 'pt' ? car.fuel_type.name_pt : 
                       i18n.language === 'ru' ? car.fuel_type.name_ru : car.fuel_type.name}
                    </div>
                    <div>
                      <i className="fas fa-cog mr-2"></i>
                      {t(car.transmission)}
                    </div>
                    <div>
                      <i className="fas fa-map-marker-alt mr-2"></i>
                      {car.location}
                    </div>
                  </div>
                  <button className="w-full mt-4 bg-blue-600 text-white py-2 rounded-md hover:bg-blue-700 transition duration-300">
                    {t('viewDetails')}
                  </button>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="text-center py-12">
            <i className="fas fa-car text-6xl text-gray-400 mb-4"></i>
            <h3 className="text-xl font-semibold text-gray-900 mb-2">{t('noCarsFound')}</h3>
            <p className="text-gray-600">{t('tryAdjusting')}</p>
          </div>
        )}
      </div>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div>
              <h3 className="text-lg font-semibold mb-4">AutoSales</h3>
              <p className="text-gray-400">{t('trustedPartner')}</p>
            </div>
            <div>
              <h4 className="text-lg font-semibold mb-4">{t('quickLinks')}</h4>
              <ul className="space-y-2">
                <li><a href="#" className="text-gray-400 hover:text-white transition duration-300">{t('browseCars')}</a></li>
                <li><a href="#" className="text-gray-400 hover:text-white transition duration-300">{t('sellYourCar')}</a></li>
                <li><a href="#" className="text-gray-400 hover:text-white transition duration-300">{t('contactUs')}</a></li>
              </ul>
            </div>
            <div>
              <h4 className="text-lg font-semibold mb-4">{t('contact')}</h4>
              <p className="text-gray-400">{t('email')}</p>
              <p className="text-gray-400">{t('phone')}</p>
            </div>
          </div>
          <div className="border-t border-gray-800 mt-8 pt-8 text-center">
            <p className="text-gray-400">&copy; 2024 AutoSales. {t('allRightsReserved')}</p>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;
