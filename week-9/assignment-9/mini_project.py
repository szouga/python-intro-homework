import os
import requests

def get_population(country):
    return country["population"]


def option_two(user_region_input, full_countries_list):
    #region = full_countries_list['region']
    user_region_list = []
    for country in full_countries_list:
        if user_region_input == country['region']:
            user_region_list.append(country)
        
        
    if user_region_list != []:
        #user_region_list = sorted(user_region_list['population'], reverse=True)
        sorted_countries = sorted(user_region_list, key=get_population, reverse=True)
        formatted_results = []
        for country in sorted_countries:
            formatted_results.append(f"{country['name']} — Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']}")
        return "\n".join(formatted_results)

    else:
        return "Region not found. Please check spelling or try again"
    
    

def option_one(user_search_input, full_countries_list):
    user_search_list = []
    for country in full_countries_list:
        if user_search_input in country['name'].lower():
            user_search_list.append(f"{country['name']} — Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']}")
    if user_search_list != []:
        return "\n".join(user_search_list)
    else:
        return f"No country found with: {user_search_input}"
    
            
def menu():
    print("=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")
    


API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()


url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"
headers = {"Authorization": f"Bearer {API_KEY}"}


    
try:
    # Fetch the data ONCE when this module is imported
    response = requests.get(url, headers=headers)
    status_code = response.status_code
    if status_code != 200:
        print("Server is failing. Check your connection")
        exit()
    countries_data = response.json()
    countries_data = countries_data["data"]["objects"]
    countries_list = []
    for country in countries_data:
        capitals = country.get('capitals')
        if capitals:
            capitals = capitals[0]['name']
        else:
            capitals = "N/A"
        clean_country_data = {
            "name": country['names']['common'],
            "capital": capitals,
            "region": country['region'],
            "population": country['population']
        }
        
        
        countries_list.append(clean_country_data)
    #print(countries_list)
    
    
except requests.exceptions.RequestException:
    print("\nError missing data")
    exit()
    
user_input = 0
while user_input != 3:
    try:
        menu()
        user_input = int(input("Choose an option (1-3):"))
        if user_input == 1:
            user_search_input = input("Search: ").lower().strip()
            print(option_one(user_search_input, countries_list))
            
        elif user_input == 2:
            user_region_input = input("Enter a region: ").title().strip()
            print(option_two(user_region_input, countries_list))
            
        elif user_input == 3:
            break
        else:
            print("Please input a numerical value between 1 and 3")
            
    except ValueError as ve:
        print("Input a numerical value")
        
