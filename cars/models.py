from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _


class Brand(models.Model):
    name = models.CharField(max_length=100, verbose_name=_('Brand Name'))
    country = models.CharField(max_length=100, verbose_name=_('Country'))
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('Brand')
        verbose_name_plural = _('Brands')
        ordering = ['name']

    def __str__(self):
        return self.name


class FuelType(models.Model):
    name = models.CharField(max_length=50, verbose_name=_('Fuel Type'))
    name_pt = models.CharField(max_length=50, verbose_name=_('Fuel Type (Portuguese)'))
    name_ru = models.CharField(max_length=50, verbose_name=_('Fuel Type (Russian)'))

    class Meta:
        verbose_name = _('Fuel Type')
        verbose_name_plural = _('Fuel Types')

    def __str__(self):
        return self.name


class Car(models.Model):
    TRANSMISSION_CHOICES = [
        ('manual', _('Manual')),
        ('automatic', _('Automatic')),
        ('semi_automatic', _('Semi-automatic')),
    ]

    CONDITION_CHOICES = [
        ('excellent', _('Excellent')),
        ('good', _('Good')),
        ('fair', _('Fair')),
        ('poor', _('Poor')),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_('Owner'))
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, verbose_name=_('Brand'))
    model = models.CharField(max_length=100, verbose_name=_('Model'))
    year = models.PositiveIntegerField(verbose_name=_('Year'))
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Price (€)'))
    mileage = models.PositiveIntegerField(verbose_name=_('Mileage (km)'))
    fuel_type = models.ForeignKey(FuelType, on_delete=models.CASCADE, verbose_name=_('Fuel Type'))
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_CHOICES, verbose_name=_('Transmission'))
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, verbose_name=_('Condition'))
    description = models.TextField(blank=True, verbose_name=_('Description'))
    location = models.CharField(max_length=200, verbose_name=_('Location'))
    phone = models.CharField(max_length=20, verbose_name=_('Phone'))
    email = models.EmailField(verbose_name=_('Email'))
    is_active = models.BooleanField(default=True, verbose_name=_('Is Active'))
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _('Car')
        verbose_name_plural = _('Cars')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.brand.name} {self.model} ({self.year})"


class CarImage(models.Model):
    car = models.ForeignKey(Car, related_name='images', on_delete=models.CASCADE, verbose_name=_('Car'))
    image = models.ImageField(upload_to='car_images/', verbose_name=_('Image'))
    is_primary = models.BooleanField(default=False, verbose_name=_('Primary Image'))
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('Car Image')
        verbose_name_plural = _('Car Images')

    def __str__(self):
        return f"Image for {self.car}"
