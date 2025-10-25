from rest_framework import viewsets, mixins
from products.models import product
from products.serializers import ProductSerializer


class ProductViewSets(viewsets.ModelViewSet):
    queryset = product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk' #default



class ProductGenericViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet

):
    queryset = product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'

# product_list_view = ProductGenericViewSet.as_view({'get':'list'})
# product_detail_view = ProductGenericViewSet.as_view({'get':'retrieve'})