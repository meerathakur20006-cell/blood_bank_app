import geocoder

def get_location():

    try:
        g = geocoder.ip('me')

        if g and g.latlng:
            return g.latlng

    except:
        pass

    # fallback location (Mumbai)
    return [19.0760,72.8777]