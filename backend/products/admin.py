from django.contrib import admin
from .models import Brand, Product, Review
@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin): list_display = ("name","slug"); prepopulated_fields = {"slug":("name",)}
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name","brand","volume_ml","price_rial","stock","is_active")
    list_filter = ("brand","volume_ml","is_active","gender")
    search_fields = ("name","brand__name")
    prepopulated_fields = {"slug":("name",)}
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin): list_display = ("product","display_name","rating","is_demo")
