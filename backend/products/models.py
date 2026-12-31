from django.db import models
class Brand(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(unique=True)
    def __str__(self): return self.name

class Product(models.Model):
    GENDER = [("unisex","یونیسکس"),("women","زنانه"),("men","مردانه")]
    name = models.CharField(max_length=220)
    slug = models.SlugField(unique=True)
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name="products")
    volume_ml = models.PositiveSmallIntegerField(default=100)
    price_rial = models.PositiveBigIntegerField()
    stock = models.PositiveIntegerField(default=0)
    fragrance_family = models.CharField(max_length=100, blank=True)
    scent_profile = models.CharField(max_length=240, blank=True)
    gender = models.CharField(max_length=12, choices=GENDER, default="unisex")
    description = models.TextField(blank=True)
    image_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="reviews")
    display_name = models.CharField(max_length=80)
    body = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5)
    is_demo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.product} - {self.display_name}"
