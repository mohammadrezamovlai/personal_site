from rest_framework.routers import DefaultRouter
from .views import ProductsView

router = DefaultRouter()
router.register(r'products', ProductsView)

urlpatterns = router.urls