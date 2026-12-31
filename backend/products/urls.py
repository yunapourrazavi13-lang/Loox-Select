from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, BrandViewSet
router = DefaultRouter()
router.register("products", ProductViewSet)
router.register("brands", BrandViewSet)
urlpatterns = router.urls
