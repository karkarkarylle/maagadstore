from rest_framework.routers import DefaultRouter
from .views import (
    CustomerViewSet,
    ProductViewSet,
    OrderViewSet,
    OrderProductViewSet,
)

router = DefaultRouter()
router.register("customers", CustomerViewSet)
router.register("products", ProductViewSet)
router.register("orders", OrderViewSet)
router.register("order-products", OrderProductViewSet)

urlpatterns = router.urls
