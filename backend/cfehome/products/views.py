
from django.shortcuts import render
from api.models import api
from api.serializers import ApiSerializer
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.

@api_view(['GET','POST'])
def products_view(request,*args,**kwargs):
    instance = api.objects.all().order_by('?').first()
    data = {}
    if instance:
        data = ApiSerializer(instance).data
    return Response(data)



