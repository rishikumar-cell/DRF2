from rest_framework.routers import DefaultRouter
from genericAPI.viewsets import ProductViewSets,ProductGenericViewSet


router = DefaultRouter()
router.register('products', ProductGenericViewSet,
                basename='products')
 
urlpatterns = router.urls
print(urlpatterns)

