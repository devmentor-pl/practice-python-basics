import requests


def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data["current_condition"][0]["temp_C"], "°C"

    else:
        return "Błąd pobierania danych"


print(fetch_data("https://wttr.in/Gdansk?format=j1"))
