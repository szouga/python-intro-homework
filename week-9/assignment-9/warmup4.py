import requests

try:
    response = requests.get("https://thisurldoesnotexist.example.com")
    status_code = response.status_code
    
    if status_code != 200:
        print("Error status code not 200")
    else:
        output = response.json()
        print(output)
except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Please check connection and try again.")