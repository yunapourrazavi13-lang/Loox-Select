from rest_framework import serializers
from .models import Product, Brand, Review
class BrandSerializer(serializers.ModelSerializer):
    class Meta: model = Brand; fields = ["id","name","slug"]
class ReviewSerializer(serializers.ModelSerializer):
    class Meta: model = Review; fields = ["id","display_name","body","rating","is_demo","created_at"]
class ProductSerializer(serializers.ModelSerializer):
    brand_name = serializers.CharField(source="brand.name", read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    class Meta:
        model = Product
        fields = ["id","name","slug","brand","brand_name","volume_ml","price_rial","stock",
                  "fragrance_family","scent_profile","gender","description","image_url","reviews"]
