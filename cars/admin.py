from django.contrib import admin
from .models import Brand, FuelType, Car, CarImage


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'country', 'created_at']
    search_fields = ['name', 'country']
    list_filter = ['country', 'created_at']


@admin.register(FuelType)
class FuelTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'name_pt', 'name_ru']


class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 1


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['brand', 'model', 'year', 'price', 'location', 'is_active', 'created_at']
    list_filter = ['brand', 'year', 'fuel_type', 'transmission', 'condition', 'is_active', 'created_at']
    search_fields = ['brand__name', 'model', 'location', 'description']
    inlines = [CarImageInline]
    readonly_fields = ['created_at', 'updated_at']


@admin.register(CarImage)
class CarImageAdmin(admin.ModelAdmin):
    list_display = ['car', 'is_primary', 'created_at']
    list_filter = ['is_primary', 'created_at']
