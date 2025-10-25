from django.shortcuts import render
from rest_framework import generics, mixins, permissions, authentication
from products.models import product
from products.serializers import ProductSerializer
from api.permissions import IsStaffEditorPermission
from api.authentication import TokenAuthentication
from api.mixins import StaffEditorPermissionMixin
# Create your views here.


#Django Rest Framework CreateAPI view
class ProductCreateView(
    StaffEditorPermissionMixin,
    generics.CreateAPIView):
    queryset = product.objects.all()
    serializer_class = ProductSerializer
   # permission_classes = [permissions.IsAdminUser,IsStaffEditorPermission]


    def perform_create(self, serializer):
        print(serializer.validated_data)
        title = serializer.validated_data.get('title')
        content = serializer.validated_data.get('content')
        if content is None:
            content = title

        serializer.save(content=content)
product_create_view = ProductCreateView.as_view()

#generic list create api view to create objects 
class ProductListCreateAPIView(
    StaffEditorPermissionMixin,
    generics.ListCreateAPIView):
    queryset = product.objects.all()
    serializer_class = ProductSerializer
#     authentication_classes = [authentication.SessionAuthentication,
#                               TokenAuthentication]
#    # permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    #permission_classes = [permissions.IsAdminUser,IsStaffEditorPermission]

   # permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        title = serializer.validated_data.get('title')
        content = serializer.validated_data.get('content')
        #email = serializer.validated_data.pop('email')
        if content is None:
            content = title
        serializer.save(content=content)

    def get_queryset(self,*args, **kwargs):
        qs = super().get_queryset(*args,**kwargs)
        request = self.request
        user = request.user
        if not user.is_authenticated:
            return product.objects.none()
        #print(request.user)
        return qs.filter(user = request.user)
    

product_list_create_api_view = ProductListCreateAPIView.as_view()

#it the django rest framework generic RetriveAPI View
class ProductDetailAPIView(generics.RetrieveAPIView):
    queryset = product.objects.all()
    serializer_class = ProductSerializer
   # permission_classes = [permissions.IsAdminUser,IsStaffEditorPermission]

product_detail_view  = ProductDetailAPIView.as_view()

###########  DJANGO REST FRAMEWORK GENERICS LISTAPIVIEW  AND LISTCREATEAPIVIEW
#this methods will use get request in client api call

class ProductListAPIView(
    StaffEditorPermissionMixin,
    generics.ListAPIView):

    queryset = product.objects.all()
    serializer_class = ProductSerializer
   # permission_classes = [permissions.IsAdminUser,IsStaffEditorPermission]


product_list_api_view = ProductListAPIView.as_view()


class ProductUbdateAPIView(
    StaffEditorPermissionMixin,
    generics.UpdateAPIView):
    queryset = product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'
   # permission_classes = [permissions.IsAdminUser,IsStaffEditorPermission]

    def perform_update(self, serializer):
        instance = serializer.save()
        if not instance.content:
            instance.content = instance.title
        
product_update_api_view = ProductUbdateAPIView.as_view()

class ProductDeleteAPIView(
    StaffEditorPermissionMixin,
    generics.DestroyAPIView):

    queryset = product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'
   # permission_classes = [permissions.IsAdminUser,IsStaffEditorPermission]

    def perform_destroy(self, instance):
        return super().perform_destroy(instance)
    

product_delete_apiview = ProductDeleteAPIView.as_view()






#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////






'''
GENERIC API VIEWS AND MIXINS

In Django REST Framework (DRF), GenericAPIView and Mixins 
are used together to build reusable, customizable, and efficient
views for handling common API patterns (like listing, retrieving, 
creating, updating, and deleting objects) without writing the same
code repeatedly.  


'''

class GerericMixinAPIView(
    StaffEditorPermissionMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    generics.GenericAPIView):

    queryset = product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'

    def get(self, request, *args, **kwargs):
        pk = kwargs.get('pk')
        if pk is not None:
            return self.retrieve(request, *args, **kwargs)
        return self.list(request, *args, **kwargs)
    
    def post(self,request,*args,**kwargs):
        return self.create(request, *args, **kwargs)
    
    def perform_create(self, serializer):
        title = serializer.validated_data.get('title')
        content = serializer.validated_data.get('content') or None
        if content is None:
            content = "thsi is content"
        serializer.save(content=content)
    
product_mixin_view = GerericMixinAPIView.as_view()
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////















from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
################################################################################
################# Function Based Views #########################################
################################################################################

@api_view(['GET','POST'])
def product_alt_view(request,pk=None, *args,**kwargs):
    method = request.method

    if method == 'GET':
        if pk is not None:
            obj = get_object_or_404(product, pk=pk)
            data = ProductSerializer(obj, many=True)
            return Response(data)
        queryset = product.objects.all()
        data = ProductSerializer(queryset, many=True).data
        return Response(data)
    
    if method == 'POST':
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            title = serializer.validated_data.get('title')
            content = serializer.validated_data.get('content')
            if content is None:
                content = title
            serializer.save(content=content)
            return Response(serializer.data)
        return Response({'invalid':'not good  data'}) 
    


#Session Authentication and Permissions
#User and Group Permissions with DjangoModelPermissions
#Token Authentication