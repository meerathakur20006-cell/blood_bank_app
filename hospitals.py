import requests

def find_nearby_hospitals(lat, lon):

    url = "https://overpass.kumi.systems/api/interpreter"

    query = f"""
    [out:json][timeout:25];
    (
      node["amenity"="hospital"](around:10000,{lat},{lon});
      way["amenity"="hospital"](around:10000,{lat},{lon});
      relation["amenity"="hospital"](around:10000,{lat},{lon});
    );
    out center;
    """

    try:

        response = requests.post(url, data=query)

        if response.status_code != 200:
            return []

        data = response.json()

    except Exception as e:
        print("API error:", e)
        return []

    hospitals = []

    for element in data.get("elements", []):

        name = element.get("tags", {}).get("name", "Unknown Hospital")

        if "lat" in element:
            lat_h = element["lat"]
            lon_h = element["lon"]

        elif "center" in element:
            lat_h = element["center"]["lat"]
            lon_h = element["center"]["lon"]

        else:
            continue

        hospitals.append({
            "name": name,
            "lat": lat_h,
            "lon": lon_h
        })

    return hospitals