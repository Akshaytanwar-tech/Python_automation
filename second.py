import requests

new_hires = [{'id': 2, 'name': 'Ervin Howell', 'username': 'Antonette', 'email': 'Shanna@melissa.tv', 'address': {'street': 'Victor Plains', 'suite': 'Suite 879', 'city': 'Wisokyburgh', 'zipcode': '90566-7771', 'geo': {'lat': '-43.9509', 'lng': '-34.4618'}}, 'phone': '010-692-6593 x09125', 'website': 'anastasia.net', 'company': {'name': 'Deckow-Crist', 'catchPhrase': 'Proactive didactic contingency', 'bs': 'synergize scalable supply-chains'}}]
url = "https://httpbin.org/post"
headers = {"Authorization": "Bearer TOKEN", "Content-Type": "application/json"}
for hires in new_hires:
    response = requests.post(url, headers=headers, json=hires)
    try:
        print(response.status_code)
    except requests.exceptions.RequestException:
        print("Internet error")