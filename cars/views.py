from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Brand, FuelType, Car, CarImage
from .serializers import BrandSerializer, FuelTypeSerializer, CarSerializer, CarListSerializer
from .filters import CarFilter


class BrandViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer


class FuelTypeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = FuelType.objects.all()
    serializer_class = FuelTypeSerializer


class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.filter(is_active=True).select_related('brand', 'fuel_type', 'owner').prefetch_related('images')
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = CarFilter
    search_fields = ['brand__name', 'model', 'description', 'location']
    ordering_fields = ['price', 'year', 'mileage', 'created_at']
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.action == 'list':
            return CarListSerializer
        return CarSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.action == 'list':
            return queryset
        return queryset

    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured cars (recently added, good condition)"""
        featured_cars = self.get_queryset().filter(
            condition__in=['excellent', 'good']
        )[:6]
        serializer = self.get_serializer(featured_cars, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def cheap(self, request):
        """Get cheap cars under 5000€"""
        cheap_cars = self.get_queryset().filter(price__lte=5000)[:6]
        serializer = self.get_serializer(cheap_cars, many=True)
        return Response(serializer.data)
