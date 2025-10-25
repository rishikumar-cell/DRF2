import requests
from getpass import getpass

username = input("Username :")
password = getpass("Password :")



#endpoint = "http://127.0.0.1:8000/api/products/genericAPI/1"
auth_endpoint = "http://127.0.0.1:8000/api/auth/"

#response = requests.post(endpoint, json=data)
auth_response = requests.post(auth_endpoint, json={'username':username, 'password':password})
print(auth_response.json())
#print(auth_response.text)











if auth_response.status_code == 200:
    token = auth_response.json()['token']
    headers = {
        "Authorization":f"Bearer : {token}"
    }
    
#endpoint = "http://127.0.0.1:8000/api/products/genericAPI/1"
    endpoint = "http://127.0.0.1:8000/api/products/genericAPI/list/"
 
    #response = requests.post(endpoint, json=data)
    response = requests.get(endpoint)
    print(response.json())
    #print(response.text)