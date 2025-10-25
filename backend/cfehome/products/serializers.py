#from django import forms
from rest_framework import serializers
from .models import product
from rest_framework.reverse import reverse
from . import validators

class ProductSerializer(serializers.ModelSerializer):
    my_discount = serializers.SerializerMethodField(read_only=True)
    edit_url = serializers.SerializerMethodField(read_only=True)
    url = serializers.HyperlinkedIdentityField(
        view_name = "product-details",
        lookup_field = 'pk'
    )

    '''  Validation  '''
    #This is for Title Validation
    #email = serializers.EmailField(write_only=True)
    title = serializers.CharField(validators = [
        validators.validate_title,
        validators.unique_product_title

    ])
    class Meta:
        model = product
        fields = [
            'user',
            'url',
            'edit_url',
            #'email',
            'pk',
            'title',
            'content',
            'price',
            'sale_price',
            'my_discount'
        ]


    # def validate_title(self,value):
    #     #request = self.context.get('request')
    #     #user = request.user
    #     qs = product.objects.filter(title__iexact=value)
    #     if qs.exists():
    #         raise serializers.ValidationError(f"{value} is alaready exists")
    #     return value
    
    # def create(self, validated_data):
    #    # email = validated_data.pop('email')
    #     return super().create(validated_data)
    
    # def update(self, instance, validated_data):
    #     email = validated_data.pop('email')
    #     return super().update(instance, validated_data)
    
    def get_edit_url(self,obj):
        #return f'/api/v2/products/{obj.pk}/'
        request = self.context.get('request') #self.request
        if request is None:
            return None
        return reverse("product-update", kwargs={"pk":obj.pk}, request=request)
    

    def get_my_discount(self,obj):
        if not hasattr(obj ,'id'):
            return None
        if not isinstance(obj, product):
            return None
        
        return obj.get_discount()