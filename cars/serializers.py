from rest_framework import serializers
from .models import Brand, FuelType, Car, CarImage


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ['id', 'name', 'country']


class FuelTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = FuelType
        fields = ['id', 'name', 'name_pt', 'name_ru']


class CarImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarImage
        fields = ['id', 'image', 'is_primary']


class CarSerializer(serializers.ModelSerializer):
    brand = BrandSerializer(read_only=True)
    brand_id = serializers.IntegerField(write_only=True)
    fuel_type = FuelTypeSerializer(read_only=True)
    fuel_type_id = serializers.IntegerField(write_only=True)
    images = CarImageSerializer(many=True, read_only=True)
    owner_name = serializers.CharField(source='owner.get_full_name', read_only=True)
    owner_username = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = Car
        fields = [
            'id', 'brand', 'brand_id', 'model', 'year', 'price', 'mileage',
            'fuel_type', 'fuel_type_id', 'transmission', 'condition',
            'description', 'location', 'phone', 'email', 'is_active',
            'created_at', 'updated_at', 'images', 'owner_name', 'owner_username'
        ]
        read_only_fields = ['owner', 'created_at', 'updated_at']

    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)


class CarListSerializer(serializers.ModelSerializer):
    brand = BrandSerializer(read_only=True)
    fuel_type = FuelTypeSerializer(read_only=True)
    primary_image = serializers.SerializerMethodField()
    owner_name = serializers.CharField(source='owner.get_full_name', read_only=True)

    class Meta:
        model = Car
        fields = [
            'id', 'brand', 'model', 'year', 'price', 'mileage',
            'fuel_type', 'transmission', 'condition', 'location',
            'is_active', 'created_at', 'primary_image', 'owner_name'
        ]

    def get_primary_image(self, obj):
        primary_image = obj.images.filter(is_primary=True).first()
        if primary_image:
            return CarImageSerializer(primary_image).data
        return None
