import requests

def get_user_location():
    try:
        response = requests.get("https://ipinfo.io/json")
        data = response.json()

        loc = data['loc'].split(',')
        latitude = float(loc[0])
        longitude = float(loc[1])

        return latitude, longitude
    except:
        return 19.0760, 72.8777