import requests

#endpoint = "http://127.0.0.1:8000/api/products/genericAPI/1"
endpoint = "http://127.0.0.1:8000/api/products/genericAPI/1/"



#response = requests.post(endpoint, json=data)
response = requests.get(endpoint)
print(response.json())
print(response.text)