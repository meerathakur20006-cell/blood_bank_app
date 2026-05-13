import requests

def city_to_coordinates(city):

    url = "https://nominatim.openstreetmap.org/search"

    params = {
        "q": city,
        "format": "json"
    }

    response = requests.get(url, params=params, headers={"User-Agent": "blood-bank-app"})

    data = response.json()

    if data:
        lat = float(data[0]["lat"])
        lon = float(data[0]["lon"])
        return lat, lon

    return None, None