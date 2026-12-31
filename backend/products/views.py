from rest_framework import viewsets, filters
from .models import Product, Brand
from .serializers import ProductSerializer, BrandSerializer
class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.filter(is_active=True).select_related("brand").prefetch_related("reviews")
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name","brand__name","fragrance_family","scent_profile"]
    ordering_fields = ["price_rial","created_at","name"]
class BrandViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Brand.objects.all().order_by("name")
    serializer_class = BrandSerializer
