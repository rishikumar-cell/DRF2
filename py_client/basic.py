import requests

endpoint = "https://httpbin.org/status/200"  # Go to HTTPbin.org and take that url
endpoint = "https://httpbin.org/anything"  # Go to HTTPbin.org and take that url
           #IF I place anything after the endpoint, it will give me a JSON response with that data

#requests.get() #API call without any parameters
response = requests.get(endpoint,json={"query" :"Hello world"})  # API call with endpoint

'''
here I am using the requests library to make an API call to the HTTPbin service.
The HTTPbin service is a simple HTTP request and response service that allows you to test your HTTP requests.
print(response.status_code)  # Print the status code of the response
print(response.text)  # Print the text of the response
print(response.json())  # Print the JSON response if available
# The response object contains the server's response to the HTTP request.
print(response.headers)  # Print the headers of the response
# The headers contain metadata about the response, such as content type, server, etc.
# The response object also contains the content of the response.
# The content is the raw bytes of the response.

here i am requesting the HTTPbin service by calling the api endoint.
# The response object contains the server's response to the HTTP request.
'''

print(response.status_code)  # Print the status code of the response
print(response.text)  # Print the text of the response
print(response.json())  # Print the JSON response if available
#HTTP Request --> HTML Response
#HTTP API Call --> JSON Response