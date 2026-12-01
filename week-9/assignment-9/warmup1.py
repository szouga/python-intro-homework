import requests

response = requests.get("https://api.agify.io/?name=michael")

status_code = response.status_code
data = response.json()
print(f"Status Code: {status_code}\nResponse: {data}")