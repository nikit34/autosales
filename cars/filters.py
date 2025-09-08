import django_filters
from django.db import models
from .models import Car, Brand, FuelType


class CarFilter(django_filters.FilterSet):
    brand = django_filters.ModelChoiceFilter(queryset=Brand.objects.all())
    fuel_type = django_filters.ModelChoiceFilter(queryset=FuelType.objects.all())
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    min_year = django_filters.NumberFilter(field_name='year', lookup_expr='gte')
    max_year = django_filters.NumberFilter(field_name='year', lookup_expr='lte')
    max_mileage = django_filters.NumberFilter(field_name='mileage', lookup_expr='lte')
    transmission = django_filters.ChoiceFilter(choices=Car.TRANSMISSION_CHOICES)
    condition = django_filters.ChoiceFilter(choices=Car.CONDITION_CHOICES)
    location = django_filters.CharFilter(field_name='location', lookup_expr='icontains')
    search = django_filters.CharFilter(method='filter_search')

    class Meta:
        model = Car
        fields = ['brand', 'fuel_type', 'min_price', 'max_price', 'min_year', 'max_year', 
                 'max_mileage', 'transmission', 'condition', 'location', 'search']

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            models.Q(brand__name__icontains=value) |
            models.Q(model__icontains=value) |
            models.Q(description__icontains=value) |
            models.Q(location__icontains=value)
        )
