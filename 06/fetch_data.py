import requests

def fetch_data(url):
    # Uzupełnij kod, aby pobrać dane z URL i obsłużyć ewentualny błąd
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    else:
        return "Błąd pobierania danych"
        

weather_url = "https://wttr.in/?format=3"   # Skrócona aktualna pogoda
json_placeholder = "https://jsonplaceholder.typicode.com/posts/1"  # Przykładowe dane JSON

# Testowanie funkcji
print(fetch_data(weather_url))
print(fetch_data(json_placeholder))