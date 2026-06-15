# this is the print function

"""
this is akshay and heavy
thinking 

"""
import requests

url = 'https://jsonplaceholder.typicode.com/users/2'
user_profile = []

headers = {
    "Authorization": "Bearer YOUR_SECRET_API_TOKEN",
    "Accept": "application/json"
}

# Sending a GET request to fetch the data
response = requests.get(url, headers=headers)

user_profile.append(response.json())

print(user_profile)

for user in user_profile:
    print(user["name"])
    print(user["email"])
    print(user["company"]["name"])

