import requests

#endpoint = "http://127.0.0.1:8000/api/products/genericAPI/1"
endpoint = "http://127.0.0.1:8000/api/products/genericAPI/1/update/"

data = {
    'title':'This field is done!',
    
}

#response = requests.post(endpoint, json=data)
response = requests.put(endpoint,json=data)
print(response.json())
print(response.text)