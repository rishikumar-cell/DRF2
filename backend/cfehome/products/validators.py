from rest_framework import serializers
from .models import product
from rest_framework.validators import UniqueValidator



def validate_title(value):
       # request = self.context.get('request')
        #user = request.user
        qs = product.objects.filter(title__iexact=value)
        if qs.exists():
            raise serializers.ValidationError(f"{value} is alaready exists")
        return value

unique_product_title = UniqueValidator(queryset=product.objects.all())