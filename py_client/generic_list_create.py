import requests

#endpoint = "http://127.0.0.1:8000/api/products/genericAPI/1"
endpoint = "http://127.0.0.1:8000/api/products/genericAPI/list_create/"

data = {
    'title':'This field is done!',
    
}

#response = requests.post(endpoint, json=data)
response = requests.get(endpoint,json=data)
print(response.json())
print(response.text)