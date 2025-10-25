import requests

endpoint = "http://127.0.0.1:8000/new/"
#endpoint = "http://127.0.0.1:8000/api/"

#response = requests.get(endpoint,params={'abc':123},json={'data':"hello world"})
response = requests.post(endpoint,json={'title':'Django Rest Framework'})
#print(response.status_code)  # Print the status code of the response
#print(response.text)  # Print the text of the response
print(response.json)
#print(response.text)

#params are the the query parameters 
#endpoint = "http://127.0.0.1:8000/api/?this_arg=this_value"
