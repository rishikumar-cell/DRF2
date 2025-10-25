import requests


product_id = input("enter product id : \n")

try:
    product_id = int(product_id)
except:
    print(f"{product_id} is not valid")

if product_id:
#endpoint = "http://127.0.0.1:8000/api/products/genericAPI/1"
   endpoint = "http://127.0.0.1:8000/api/products/genericAPI/{product_id}/delete/"

#response = requests.post(endpoint, json=data)
   response = requests.delete(endpoint)
   print(response.status_code,response.status_code==204)
  # print(response.text)