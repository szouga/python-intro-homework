import requests

response = requests.get("https://api.agify.io/?name=michael")

data = response.json()

name = data.get("name", "Could not find 'key' in dictionary.")

age = data.get("age", "Could not find 'key' in dictionary.")

birthday = data.get("birthday", "Could not find 'key' in dictionary.")

print(f"Name: {name}\nPredicted age: {age}\nBirthday: {birthday}")
