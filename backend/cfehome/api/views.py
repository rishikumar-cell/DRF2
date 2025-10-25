from django.shortcuts import render
import json
from rest_framework.response import Response
from products.models import product
from django.http import JsonResponse
from django.forms.models import model_to_dict
from rest_framework.decorators import api_view
from products.serializers import ProductSerializer
from rest_framework import status

'''def api_home(request,*args,**kwargs):
    """
    API Home View
    """
    data = {
        "message": "Hello , Rishi!",
        "status": "success",
        "data": {
            "key1": "value1",
            "key2": "value2"
        }
    }
    print(request.GET)
    print(request.POST)
    body = request.body #gives stringified json data
    try:
        data = json.loads(body) #converting into dictionary
    except:
        pass 

    print(data)# printing the actual dictionary  data
    print(request.headers)
    data['content_type'] = request.content_type
    data['headers'] = dict(request.headers)
    data['params'] = dict(request.GET)
    return JsonResponse(data)  # Returns a JSON response with the data dictionary








@api_view(['POST'])
def api_home_2(request,*args,**kwargs):

    # if request.method != 'POST':
    #     return Response({'data':'Get Method activated'},status=405)
    data = request.data
    instance = product.objects.all().order_by('?').first()
    data = {}
    if instance:
        # data['id'] = model_data.id
        # data['title'] = model_data.title
        # data['contnet'] = model_data.content
        # data['price'] = model_data.price
        # #or 
        #data = model_to_dict(model_data, fields=["__all__"])
        data = ProductSerializer(instance).data
    return Response(data)
#Django Model Instance to Dictionary
#we need to import model_to_dict from django.forms.models 
'''


@api_view(['POST'])
def api_home(request,*args,**kwargs):

    serializer = ProductSerializer(data = request.data)
    if serializer.is_valid():
       #instance = serializer.save()
       print(serializer.data)

       return Response(serializer.data)
    return JsonResponse({'error':'invalid data'},status=400)